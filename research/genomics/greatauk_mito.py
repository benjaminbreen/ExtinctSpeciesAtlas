"""Great auk mitochondrial genomes: alignment, diversity and structure by sampling region.

python3 research/genomics/greatauk_mito.py

Reads data/raw/great-auk.gb (from fetch_ncbi.py), aligns the near-complete mitogenomes of
Thomas et al. 2017 and 2019 with MAFFT, and reports pairwise differences, haplotypes and
nucleotide diversity, overall and by the region in each isolate name, with a permutation
test of differentiation between Funk Island and the eastern Atlantic samples. This mostly
re-runs analyses of Thomas et al. 2019; it is a check of the data, not a new result.
Writes data/derived/great-auk-aligned.fasta and great-auk-mito-results.json.
"""
import itertools
import json
import random
import re
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
RAW = HERE / 'data' / 'raw' / 'great-auk.gb'
DERIVED = HERE / 'data' / 'derived'
EAST = {'Norway', 'Sweden', 'Scotland', 'England', 'Spain', 'Holland', 'Iceland'}


def records():
    for block in RAW.read_text().split('\n//'):
        acc = re.search(r'^VERSION\s+(\S+)', block, re.M)
        iso = re.search(r'/isolate="([^"]+)"', block)
        origin = block.split('ORIGIN', 1)
        if not (acc and iso and len(origin) == 2):
            continue
        seq = re.sub(r'[^acgtnACGTN]', '', re.sub(r'\d', '', origin[1])).upper()
        if len(seq) > 15000:
            yield acc.group(1), iso.group(1), seq


def region(isolate):
    if 'LastGA' in isolate:
        return 'Iceland (Eldey 1844)'
    place = isolate.split('_', 1)[1] if '_' in isolate else isolate
    return 'Funk Island' if place == 'FunkIsland' else place


def align(seqs):
    DERIVED.mkdir(parents=True, exist_ok=True)
    raw = DERIVED / 'great-auk-unaligned.fasta'
    raw.write_text(''.join(f'>{name}\n{seq}\n' for name, seq in seqs.items()))
    out = subprocess.run(['mafft', '--auto', '--thread', '-1', '--quiet', str(raw)],
                         capture_output=True, text=True, check=True).stdout
    aligned = {}
    for chunk in out.split('>')[1:]:
        name, *lines = chunk.split('\n')
        aligned[name.strip()] = ''.join(lines).upper()
    (DERIVED / 'great-auk-aligned.fasta').write_text(out)
    return aligned


def distance(a, b, sites):
    return sum(a[i] != b[i] for i in sites)


def diversity(names, aligned, sites):
    pairs = list(itertools.combinations(names, 2))
    if not pairs:
        return None
    return sum(distance(aligned[x], aligned[y], sites) for x, y in pairs) / len(pairs) / len(sites)


def hudson_fst(pop1, pop2, aligned, sites):
    within = (sum(distance(aligned[x], aligned[y], sites) for x, y in itertools.combinations(pop1, 2)) /
              max(1, len(pop1) * (len(pop1) - 1) // 2) +
              sum(distance(aligned[x], aligned[y], sites) for x, y in itertools.combinations(pop2, 2)) /
              max(1, len(pop2) * (len(pop2) - 1) // 2)) / 2
    between = sum(distance(aligned[x], aligned[y], sites) for x in pop1 for y in pop2) / (len(pop1) * len(pop2))
    return 1 - within / between


def main():
    seqs, labels = {}, {}
    for acc, iso, seq in records():
        seqs[acc] = seq
        labels[acc] = {'isolate': iso, 'region': region(iso)}
    aligned = align(seqs)
    names = sorted(aligned)
    length = len(aligned[names[0]])
    # Sites with an unambiguous base in every sequence.
    sites = [i for i in range(length) if all(aligned[n][i] in 'ACGT' for n in names)]
    variable = [i for i in sites if len({aligned[n][i] for n in names}) > 1]
    haplotypes = {}
    for n in names:
        haplotypes.setdefault(''.join(aligned[n][i] for i in variable), []).append(n)
    by_region = {}
    for n in names:
        by_region.setdefault(labels[n]['region'], []).append(n)
    funk = by_region.get('Funk Island', [])
    east = [n for n in names if labels[n]['region'] in EAST]
    observed = hudson_fst(funk, east, aligned, variable)
    rng = random.Random(1)
    pooled, hits, trials = funk + east, 0, 2000
    for _ in range(trials):
        rng.shuffle(pooled)
        if hudson_fst(pooled[:len(funk)], pooled[len(funk):], aligned, variable) >= observed:
            hits += 1
    last = [n for n in names if 'LastGA' in labels[n]['isolate']]
    nearest = {}
    for n in last:
        others = sorted((distance(aligned[n], aligned[m], sites), m) for m in names if m != n)
        nearest[labels[n]['isolate']] = [(d, labels[m]['isolate']) for d, m in others[:4]]
    result = {
        'sequences': len(names), 'alignment_length': length, 'complete_sites': len(sites),
        'segregating_sites': len(variable), 'haplotypes': len(haplotypes),
        'shared_haplotypes': [[labels[n]['isolate'] for n in group] for group in haplotypes.values() if len(group) > 1],
        'nucleotide_diversity': diversity(names, aligned, sites),
        'by_region': {r: {'n': len(v), 'pi': diversity(v, aligned, sites)} for r, v in sorted(by_region.items())},
        'funk_vs_east': {'n_funk': len(funk), 'n_east': len(east), 'hudson_fst': observed,
                         'permutation_p': (hits + 1) / (trials + 1)},
        'last_pair_nearest': nearest,
        'labels': labels,
    }
    (HERE / 'great-auk-mito-results.json').write_text(json.dumps(result, indent=1) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k != 'labels'}, indent=1))


if __name__ == '__main__':
    main()
