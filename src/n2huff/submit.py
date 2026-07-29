import shutil
import n2huff
import n2huff.job
import concurrent.futures
import pickle
from typing import Dict, Any, List
import os

def local(cfg: n2huff.configuration.SchedulerConfig, jobs: List[Dict[str, Any]]):
    """
    Submit the fit jobs in parallel on the local machine.

    Parameters
    ----------
    cfg : SchedulerConfig
        The configuration object containing the submission settings.
    jobs : List[Dict[str, Any]]
        The list of jobs to be submitted, where each job is a dictionary containing all necessary settings.

    Returns
    -------
    ret : None
        All output of each job is saved to the output directory defined in the configuration.
    """

    results = []
    with concurrent.futures.ProcessPoolExecutor(max_workers = cfg.max_jobs) as executor:
        futures = [executor.submit(n2huff.job.run_job, **job) for job in jobs]
        results = []
        for future in futures:
            try:
                results.append(future.result())
            except Exception as exc:
                results.append(None)
                print(f"Job generated an exception: {exc}")

    # Return.
    return

def slurm(cfg: n2huff.configuration.SchedulerConfig, jobs: List[Dict[str, Any]]):
    """
    Submit the fit jobs to a SLURM scheduler.

    Parameters
    ----------
    cfg : SchedulerConfig
        The configuration object containing the submission settings.
    jobs : List[Dict[str, Any]]
        The list of jobs to be submitted, where each job is a dictionary containing all necessary settings.

    Returns
    -------
    ret : None
        All output of each job is saved to the output directory defined in the configuration.
    """


    for job in jobs:

        # Pickle the job configuration.
        job_file_name = f"{job['job_dir']}/job.pkl"
        with open(job_file_name, "wb") as f:
            pickle.dump(job, f)

        # Prepare the job submission python script.
        # It retrieves the job configuration from the pickled file and runs the run_job function.
        # This script is executed by the bash script.
        python_script_name = f"{job['job_dir']}/job.py"
        with open(python_script_name, "w") as f:
            f.write("import pickle\n")
            f.write("import n2huff.job\n")
            f.write(f"with open('{job_file_name}', 'rb') as f:\n")
            f.write("    job = pickle.load(f)\n")
            f.write("n2huff.job.run_job(**job)\n")

    # Prepare the job submission bash script.
    # Note that this is done outside the loop, since we are submitting a job array,
    # so only one bash script is needed.
    # Note that all the job directories have the same parent directory.
    if len(jobs) > 0:
        run_dir = f"{jobs[0]['job_dir']}/.."

        # For the submission of the job array:
        # map each job index to the corresponding job directory.
        # The dir names will be read using sed.
        with open(f'{run_dir}/folders.txt', 'w') as f:
            for job in jobs:
                f.write(f"{job['job_dir']}\n")

        # Prepare the job array submission bash script.
        bash_script_name = f"{run_dir}/job.sh"
        with open(bash_script_name, "w") as f:
            f.write("#!/bin/bash\n")
            f.write(f"#SBATCH --array=1-{len(jobs)}%{cfg.n_running_jobs}\n")
            f.write(f"#SBATCH --partition={cfg.partition}\n")
            f.write(f"#SBATCH --job-name=n2h\n")
            f.write(f"#SBATCH --output={run_dir}/job_%a/slurm.out\n")
            f.write(f"#SBATCH --error={run_dir}/job_%a/slurm.err\n")
            f.write(f"#SBATCH --ntasks={cfg.ntasks}\n")
            f.write(f"#SBATCH --cpus-per-task={cfg.cpus_per_task}\n")
            f.write(f"#SBATCH --time={cfg.time}\n")
            f.write(f"#SBATCH --mem={cfg.mem}\n")
            f.write(f"cd {os.getcwd()}\n")
            f.write("source venv/bin/activate\n")
            f.write(f"FOLDER=$(sed -n \"${{SLURM_ARRAY_TASK_ID}}p\" {run_dir}/folders.txt)\n")
            f.write(f"cd $FOLDER\n")
            f.write(f"python job.py\n")

        # Run the slurm job submission command.
        os.system(f"{cfg.command} {bash_script_name}")

    # Exit the program execution and tell the user to rerun after the jobs are finished.
    raise SystemExit(
        "All jobs have been submitted to the SLURM scheduler. "
        "Please wait for the jobs to finish and then rerun the script to collect the results."
        "Rerun with the same configuration and add the option hydra.run.dir=outputs/YYYY-MM-DD/HH-MM-SS/"
    )

    # Return.
    return

def htcondor(cfg: n2huff.configuration.SchedulerConfig, jobs: List[Dict[str, Any]]):
    """
    Submit the fit jobs to a HTCondor scheduler.

    Parameters
    ----------
    cfg : SchedulerConfig
        The configuration object containing the submission settings.
    jobs : List[Dict[str, Any]]
        The list of jobs to be submitted, where each job is a dictionary containing all necessary settings.

    Returns
    -------
    ret : None
        All output of each job is saved to the output directory defined in the configuration.
    """


    for job in jobs:

        # Pickle the job configuration.
        job_file_name = f"{job['job_dir']}/job.pkl"
        with open(job_file_name, "wb") as f:
            pickle.dump(job, f)

        # Names of the submission scripts.
        bash_script_name = f"{job['job_dir']}/job.sh"
        python_script_name = f"{job['job_dir']}/job.py"

        # Prepare the job submission bash script.
        with open(bash_script_name, "w") as f:
            f.write(f"#!/bin/bash\n")
            f.write(f"source {os.getcwd()}/venv/bin/activate\n")
            # f.write(f"cd {job['job_dir']}\n")
            f.write(f"python {python_script_name}\n")

        # Prepare the job submission python script.
        # It retrieves the job configuration from the pickled file and runs the run_job function.
        # This script is executed by the bash script.
        with open(python_script_name, "w") as f:
            f.write("import pickle\n")
            f.write("import n2huff.job\n")
            f.write(f"with open('{job_file_name}', 'rb') as f:\n")
            f.write("    job = pickle.load(f)\n")
            f.write("n2huff.job.run_job(**job)\n")

        # Create a submission file "job.sub"
        sub_file_name = f"{job['job_dir']}/job.sub"
        with open(sub_file_name, "w") as f:
            f.write(f"executable              = {bash_script_name}\n")
            f.write(f"universe                = {cfg.universe}\n")
            f.write(f"should_transfer_files   = {cfg.should_transfer_files}\n")
            f.write(f"when_to_transfer_output = {cfg.when_to_transfer_output}\n")
            f.write(f"error                   = job.err\n")
            f.write(f"output                  = job.out\n")
            f.write(f"log                     = job.log\n")
            f.write(f"request_cpus            = {cfg.request_cpus}\n")
            f.write(f"request_memory          = {cfg.request_memory}\n")
            f.write(f"queue\n")
            f.write(f"+JobFlavour             = \"{cfg.job_flavour}\"\n")




        # Run the HTCondor job submission command.
        os.system(f"condor_submit {sub_file_name}")

    # Exit the program execution and tell the user to rerun after the jobs are finished.
    raise SystemExit(
        "All jobs have been submitted to the HTCondor scheduler. "
        "Please wait for the jobs to finish and then rerun the script to collect the results."
        "Rerun with the same configuration and add the option hydra.run.dir=outputs/YYYY-MM-DD/HH-MM-SS/"
    )


    # Return.
    return

