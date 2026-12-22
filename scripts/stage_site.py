"""Stage only reviewed static source assets. Never includes scene data, PDFs or QA outputs."""
import argparse
import shutil
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]


def stage(destination):
    destination=destination.resolve()
    if not destination.is_relative_to(ROOT/'build'):
        raise ValueError('Choose a fresh output directory inside build/.')
    if destination.exists():
        raise FileExistsError('Output already exists; choose a new --output path to avoid stale or unrelated files.')
    if (ROOT/'assets/bibtex.md').read_bytes()!=(ROOT/'docs/citation.bib').read_bytes():
        raise ValueError('Synchronize assets/bibtex.md to docs/citation.bib first.')
    if (ROOT/'assets/nfb-citation.md').read_bytes()!=(ROOT/'docs/nfb-citation.bib').read_bytes():
        raise ValueError('Synchronize assets/nfb-citation.md to docs/nfb-citation.bib first.')
    files=[Path(name) for name in ['index.html','pilot.css','pilot.mjs','citation.bib','nfb-citation.bib','images/cleanup-results.png','media/how-it-works.mp4','media/posters/how-it-works.jpg','fonts/roboto-latin.woff2','fonts/OFL.txt','cleanup/NOTICE.txt']]
    files.extend(Path(name) for name in [
        'media/results/3dgs/dl3dv/dl3dv_car_set2.gif',
        'media/results/3dgs/dl3dv/dl3dv_red_botanical_garden.gif',
        'media/results/3dgs/dl3dv/dl3dv_redcar.gif',
        'media/results/3dgs/nerfbusters/aloe.gif',
        'media/results/3dgs/nerfbusters/plant.gif',
        'media/results/3dgs/nerfbusters/table.gif',
        'media/results/3dgs/on-the-go/corner.gif',
        'media/results/3dgs/tnt/Francis.gif',
        'media/results/3dgs/tnt/Horse.gif',
        'media/results/flashsplat/robustnerf/android.gif',
        'media/results/flashsplat/robustnerf/statue.gif',
        'media/results/flashsplat/nvos/fern.gif',
        'media/results/t3dgs/tnt/Francis.gif',
        'media/results/t3dgs/tnt/Lighthouse.gif',
        'media/results/t3dgs/tnt/m60.gif',
        'media/results/ludvig/tnt/m60.gif',
        'media/results/ludvig/tnt/Francis.gif',
        'media/results/ludvig/nerfbusters/car.gif',
        'media/results/gaussiancut/nerfbusters/table.gif',
        'media/results/gaussiancut/dl3dv/dl3dv_courthouses.gif',
        'media/results/gaussiancut/dl3dv/dl3dv_super_markets.gif',
    ])
    for directory in ['selection','cleanup']:
        files.extend(p.relative_to(ROOT/'docs') for p in sorted((ROOT/'docs'/directory).glob('*.mjs')))
    for rel in files:
        source=ROOT/'docs'/rel
        if not source.is_file() or source.is_symlink():raise ValueError(f'Invalid static source: {source}')
    destination.mkdir(parents=True)
    for rel in files:
        target=destination/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/'docs'/rel,target)
    shutil.copyfile(ROOT/'LICENSE',destination/'LICENSE.txt')
    print(f'Staged {len(files)+1} static files, {sum(p.stat().st_size for p in destination.rglob("*") if p.is_file()):,} bytes at {destination}')
    print('Application staged. Add the pinned sample with scripts/stage_sample.py to enable Explore roses.')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--output',type=Path,default=ROOT/'build/site');args=parser.parse_args();stage(args.output)
