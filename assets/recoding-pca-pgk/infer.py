"""Generate dataset-specific PCA inputs with CSUBST 1.15.0.

Run once per backend: python infer.py BACKEND --device cuda --model-dir PATH
Inputs are the bundled trimmed PGK alignment (used for all three predictors).
"""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from csubst import ete, genetic_code, recoding, structural_alphabet, sequence

parser = argparse.ArgumentParser()
parser.add_argument('backend', choices=['fixed', 'esm3di-35m', 'prostt5-cnn', 'prostt5'])
parser.add_argument('--device', default='cpu')
parser.add_argument('--model-dir', default='')
parser.add_argument('--cache-dir', default='')
args = parser.parse_args()
root = Path(__file__).resolve().parent
g = {'alignment_file': str(root / 'PGK.alignment.fa'),
     'full_cds_alignment_file': str(root / 'PGK.alignment.fa'),
     'tree': ete.PhyloNode((root / 'PGK.tree.nwk').read_text(), format=1),
     'codon_table': genetic_code.get_codon_table(1),
     'amino_acid_orders': np.array(list(recoding._CANONICAL_AA)),
     'threads': 4, 'sa_backend': args.backend, 'sa_batch_size': 4,
     'prostt5_device': args.device, 'prostt5_no_download': True,
     'prostt5_local_dir': args.model_dir, 'resource_cache_dir': args.cache_dir,
     'prostt5_cache': True, 'prostt5_cache_file': str(root / (args.backend + '-cache.tsv'))}
if args.backend == 'fixed':
    groups = recoding._get_scheme_groups_for_pca(g, require_auto=True)
    result = {'groups': groups, 'features': {k: recoding._build_co_cluster_feature_vector(v).tolist()
                                           for k, v in groups.items()}}
else:
    aa = structural_alphabet.build_tip_aa_alignment_from_full_cds(g)
    states = structural_alphabet.build_tip_3di_alignment_from_full_cds(g, output_path=None)
    # The production PCA helper reuses exactly these cached predictions.
    vector = recoding._build_3di20_dataset_feature_vector(g)
    assert vector is not None and vector.shape == (190,) and np.isfinite(vector).all()
    assert set(aa) == set(states)
    assert all(len(aa[k]) == len(states[k]) for k in aa)
    result = {'backend': args.backend, 'device': args.device,
              'aa_alignment': aa, 'state_alignment': states, 'features': vector.tolist()}
result['input_sha256'] = hashlib.sha256((root / 'PGK.alignment.fa').read_bytes()).hexdigest()
(root / (args.backend + '.json')).write_text(json.dumps(result, indent=2) + '\n')
print('COMPLETE', args.backend, flush=True)
