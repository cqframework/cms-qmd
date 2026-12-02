"""Regenerate input/pagecontent/terminology_usage.md.

Traces the bindings of every US Quality Core profile and extension through US Core to base FHIR R4,
resolves the bound value sets to code systems, compares them with the measure value sets
(input/vocabulary/valueset/external) and the code systems declared in the shared libraries, and
renders the Terminology Usage page from terminology_usage.template.md.

Steps (each can also be run on its own; intermediate files go to build/, which is not committed):
  binding_trace.py  bindings and code systems from the FHIR packages  -> build/bindings.json, codesystems.csv
  classify.py       evidence of use in this guide                      -> build/evidence.json
  report.py         category, rationale, and VSAC support for each     -> build/codesystem-availability.csv
                    code system (VSAC support from
                    data/VSAC-production-terminology-capabilities.json)
  gen_page.py       markdown tables                                    -> build/table_*.md

Requires the packages listed in binding_trace.py ORDER in ~/.fhir/packages (a build of this IG
installs most of them). The category judgements for code systems without direct evidence of use
are in report.py OVERRIDE; the page text is in terminology_usage.template.md.

Usage: python scripts/terminology_usage/generate.py
"""
import os, runpy, sys

HERE = os.path.dirname(os.path.abspath(__file__))
BUILD = os.path.join(HERE, 'build')
PAGE = os.path.abspath(os.path.join(HERE, '..', '..', 'input', 'pagecontent', 'terminology_usage.md'))

for step in ('binding_trace.py', 'classify.py', 'report.py', 'gen_page.py'):
    print('==', step, file=sys.stderr)
    runpy.run_path(os.path.join(HERE, step), run_name='__main__')

page = open(os.path.join(HERE, 'terminology_usage.template.md'), encoding='utf-8').read()
for key in ('VS', 'VSP', 'LOGIC', 'UNITS', 'CODE', 'NO'):
    table = open(os.path.join(BUILD, f'table_{key}.md'), encoding='utf-8').read().rstrip()
    page = page.replace('{{' + key + '}}', table)
assert '{{' not in page.replace('{{site', ''), 'unreplaced placeholder in template'
with open(PAGE, 'w', encoding='utf-8', newline='\n') as f:
    f.write(page)
print('wrote', PAGE, file=sys.stderr)
