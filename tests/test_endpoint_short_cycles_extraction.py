from pathlib import Path
import json,re,unittest
ROOT=Path(__file__).resolve().parents[1]
ARCHIVE=ROOT/'archive/6178a99/papers/01-luce-boundary-cycle-laws/luce-boundary-cycle-laws.tex'
ACTIVE=ROOT/'papers/endpoint-short-cycles/endpoint-short-cycles.tex'
BLOCKS=[('\\subsection{The exponential race}', '\\subsection{Gumbel priorities}', '% BEGIN ARCHIVED BLOCK: exponential-race-input', '% END ARCHIVED BLOCK: exponential-race-input'), ('\\subsection{Gumbel priorities}', '\\begin{remark}[The derivative cancellation]', '% BEGIN ARCHIVED BLOCK: gumbel-threshold-input', '% END ARCHIVED BLOCK: gumbel-threshold-input'), ('\\subsection{Analytic input}', '\\subsection{A permuton-level obstruction}', '% BEGIN ARCHIVED BLOCK: analytic-input', '% END ARCHIVED BLOCK: analytic-input'), ('\\begin{lemma}[Coordinatewise Fourier concentration]', '\\begin{lemma}[Anisotropic terminal local CLT]', '% BEGIN ARCHIVED BLOCK: shared-anisotropic-toolkit', '% END ARCHIVED BLOCK: shared-anisotropic-toolkit'), ('\\section{Endpoint-regular fixed-point universality}', '\\section{Global endpoint Poisson approximation}', '% BEGIN ARCHIVED BLOCK: endpoint-regular-universality', '% END ARCHIVED BLOCK: endpoint-regular-universality'), ('\\section{Endpoint short cycles}', '\\section{Conclusions and theorem map}', '% BEGIN ARCHIVED BLOCK: endpoint-short-cycles', '% END ARCHIVED BLOCK: endpoint-short-cycles')]
class ExtractionTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.archive=ARCHIVE.read_text();cls.active=ACTIVE.read_text()
 def test_blocks_byte_preserved(self):
  companion=(ROOT/'papers/endpoint-regular-universality/endpoint-regular-universality.tex').read_text()
  for ss,se,am,bm in BLOCKS:
   with self.subTest(block=am):
    owner=self.active if (ss,se,am,bm)==BLOCKS[-1] else companion
    block=owner.split(am+'\n',1)[1].split(bm,1)[0]
    if owner is self.active:
     imports={'4.1':'lem:coord-fourier','4.4':'lem:boundary-truncated-chain',
              '4.6':'lem:projected-forward-edge-concentration','4.9':'lem:actual-mean-lower-cumulative-chernoff',
              '4.11':'lem:anisotropic-tilted-upper','5.2':'lem:endpoint-partial-sum',
              '5.3':'lem:endpoint-rv-sums','5.6':'lem:endpoint-interval-edge-blocks',
              '5.18':'prop:endpoint-kernel-powers'}
     self.assertEqual(set(re.findall(r'\\luceinput\{([0-9.]+)\}', block)),set(imports))
     for number,label in imports.items():
      self.assertIn(r'\label{'+label+'}',companion)
      block=block.replace(r'\luceinput{'+number+'}',r'\ref{'+label+'}')
    self.assertEqual(block,self.archive[self.archive.index(ss):self.archive.index(se,self.archive.index(ss))])
 def test_revised_companion_citation(self):
  source='https://github.com/long-mathematics/luce-tsetlin-permutations/blob/698ec947be17f38aacd2ee2e4ec3e62fd9948c08/papers/endpoint-regular-universality/endpoint-regular-universality.tex'
  self.assertIn(source, self.active)
 def test_reference_and_citation_closure(self):
  labs=set(re.findall(r'\\label\{([^}]+)\}',self.active));refs=set(re.findall(r'\\(?:ref|eqref|autoref)\{([^}]+)\}',self.active));self.assertFalse(refs-labs)
  cites=set();[cites.update(k.strip() for k in m.group(1).split(',')) for m in re.finditer(r'\\cite(?:\[[^\]]*\])*\{([^}]+)\}',self.active)];bib=set(re.findall(r'\\bibitem(?:\[[^\]]*\])?\{([^}]+)\}',self.active));self.assertFalse(cites-bib)
 def test_scope_and_status(self):
  [self.assertIn(t,self.active) for t in ['\\begin{theorem}[Endpoint short-cycle law]', '\\begin{proposition}[Separated endpoint entry estimate]', '\\begin{corollary}[Cycle envelope]', '\\begin{lemma}[Continuum multiplicative trace]']]
  d=next(x for x in json.loads((ROOT/'papers.json').read_text())['documents'] if x['id']=='endpoint-short-cycles');self.assertEqual(d['status'],'current-research');self.assertEqual(d['dependencies'],['endpoint-regular-universality'])
if __name__=='__main__':unittest.main()
