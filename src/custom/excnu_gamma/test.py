import pyhepmc

with pyhepmc.open("events.hepmc3") as f:
    event = next(f)

    for p in event.particles:
        if p.status == 1:
            print(
                p.pid,
                p.momentum.px,
                p.momentum.py,
                p.momentum.pz,
                p.momentum.e
            )
