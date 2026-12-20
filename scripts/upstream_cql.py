"""Read the shared MADiE libraries from their development repository, dqm-content-cms-2026.

The libraries are read from a local clone at a git ref rather than from its working tree, so that
the line numbers the generators link to match what GitHub serves. Defaults: the clone is a sibling
of this repository (../dqm-content-cms-2026) and the ref is origin/main; fetch the clone first.
Override with the DQM_CONTENT_REPO and DQM_CONTENT_REF environment variables.
"""
import os, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.environ.get('DQM_CONTENT_REPO', os.path.join(os.path.dirname(ROOT), 'dqm-content-cms-2026'))
REF = os.environ.get('DQM_CONTENT_REF', 'origin/main')
GITHUB = 'https://github.com/cqframework/dqm-content-cms-2026/blob/main/input/cql/'

# The shared libraries whose development happens in dqm-content-cms-2026
LIBRARIES = ['CQMConcepts', 'CQMElements', 'CQMInferences', 'ClaimCommon', 'ClaimElements',
             'MedicationCommon', 'FHIRBuilders', 'SupplementalDataElements',
             'CQMUSQualityCoreCommon', 'CQMCumulativeMedicationDuration']


def read(lib):
    """The CQL source of the library at REF, with LF line endings."""
    try:
        out = subprocess.run(['git', '-C', REPO, 'show', f'{REF}:input/cql/{lib}.cql'],
                             capture_output=True, check=True)
    except (OSError, subprocess.CalledProcessError) as e:
        raise SystemExit(f'Cannot read {lib}.cql at {REF} from {REPO} '
                         f'(set DQM_CONTENT_REPO / DQM_CONTENT_REF): {e}')
    return out.stdout.decode('utf-8').replace('\r\n', '\n')
