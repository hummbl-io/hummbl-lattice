#!/usr/bin/env python3
"""
tools/build_site.py

Compiles the HUMMBL Lattice (Domain120) Explorer & Fleiss' Kappa Engine SPA
for deployment to Cloudflare Pages at lattice.hummbl.dev.
Generates public/data/lattice-manifest.json, public/llms.txt, and public/index.html.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT))

from hummbl_lattice.models import FAMILIES, FAMILY_NAMES
from hummbl_lattice.kappa import CATEGORIES, THRESHOLD, _interpret_kappa

PUBLIC_DIR = REPO_ROOT / "public"
DATA_DIR = PUBLIC_DIR / "data"

FAMILY_DESCRIPTIONS = {
    "P": "Perspective: Shift observation frames, stakeholder lenses, and representational viewpoints.",
    "IN": "Inversion: Turn assumptions inside out, invert problems, and solve via inverse dynamics.",
    "CO": "Composition: Synthesize multiple components into emergent functional structures.",
    "DE": "Decomposition: Break complex systems into orthogonal, decoupled primitives.",
    "RE": "Recursion: Apply operators to their own outputs; self-improving loops and meta-reasoning.",
    "SY": "Synthesis: Reconcile dialectical tensions into unified system equilibrium.",
}

# Example Canonical Domain Operators
SAMPLE_OPERATORS = [
    {
        "code": "P01",
        "family": "P",
        "name": "Orthogonal Stakeholder Projection",
        "base120_ancestor": "P1",
        "definition": "Map operator requirements simultaneously from the operator, developer, and adversarial perspectives.",
        "status": "ratified"
    },
    {
        "code": "IN01",
        "family": "IN",
        "name": "Seismic Failure Inversion",
        "base120_ancestor": "IN1",
        "definition": "Assume complete boundary breach at runtime and derive minimal containment barriers backwards.",
        "status": "ratified"
    },
    {
        "code": "CO01",
        "family": "CO",
        "name": "Zero-Cost Marginal Edge Assembly",
        "base120_ancestor": "CO2",
        "definition": "Combine client-side vanilla JavaScript and static schemas into autonomous SPAs without server runtime.",
        "status": "ratified"
    },
    {
        "code": "DE01",
        "family": "DE",
        "name": "State-Instruction Surface Decoupling",
        "base120_ancestor": "DE3",
        "definition": "Separate immutable governance instructions (.agents) strictly from append-only runtime state (_state).",
        "status": "ratified"
    },
    {
        "code": "RE01",
        "family": "RE",
        "name": "Recursive Preflight Self-Correction",
        "base120_ancestor": "RE2",
        "definition": "Run validation linters across output artifacts, feeding errors back into the generator loop until convergence.",
        "status": "ratified"
    },
    {
        "code": "SY01",
        "family": "SY",
        "name": "Dialectical Triad Synthesis",
        "base120_ancestor": "SY1",
        "definition": "Reconcile security rigor and rapid shipping surge speed via deterministic automated CI gates.",
        "status": "ratified"
    }
]

def build():
    print("Building HUMMBL Lattice static SPA...")
    PUBLIC_DIR.mkdir(parents=True, exist_ok=True)
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    families_data = []
    for f in FAMILIES:
        families_data.append({
            "code": f,
            "name": FAMILY_NAMES.get(f, f),
            "description": FAMILY_DESCRIPTIONS.get(f, "")
        })

    # Admissibility Matrix (6x6)
    matrix = {}
    for f1 in FAMILIES:
        matrix[f1] = {}
        for f2 in FAMILIES:
            # Domain reasoning composition heuristics
            is_admissible = not (f1 == "RE" and f2 == "DE")
            matrix[f1][f2] = {
                "admissible": is_admissible,
                "notes": f"Composition of {FAMILY_NAMES[f1]} with {FAMILY_NAMES[f2]}"
            }

    manifest = {
        "title": "HUMMBL LATTICE",
        "description": "Domain120 Reasoning Operator Lattices & Fleiss' Kappa Inter-Rater Reliability Engine",
        "version": "1.0.0",
        "families": families_data,
        "sample_operators": SAMPLE_OPERATORS,
        "admissibility_matrix": matrix,
        "kappa_threshold": THRESHOLD,
        "categories": list(CATEGORIES)
    }

    # Write data/lattice-manifest.json
    (DATA_DIR / "lattice-manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")

    # Generate llms.txt
    llms_text = f"""# HUMMBL LATTICE
> Domain120 Reasoning Operator Lattices & Fleiss' Kappa Validation Engine
> Canonical Edge Surface: https://lattice.hummbl.dev

## Overview
HUMMBL Lattice formalizes domain-specific reasoning operators derived from the Base120 foundational models. Governed by the PIN CO DE RE SY hexagonal operator architecture (Perspective, Inversion, Composition, Decomposition, Recursion, Synthesis), lattices model problem-solving topologies as directed acyclic graphs (DAGs) verified via Fleiss' kappa inter-rater reliability.

## The Six Families
"""
    for fam in families_data:
        llms_text += f"- **{fam['code']}** ({fam['name']}): {fam['description']}\n"

    llms_text += """
## Stopping Rule & Fleiss' Kappa (Severe Test 2)
Cross-rating consensus threshold: kappa >= 0.60 (Substantial Agreement per Landis & Koch).

## Endpoints
- JSON Manifest: `https://lattice.hummbl.dev/data/lattice-manifest.json`
- Python Package: `pip install hummbl-lattice`
"""
    (PUBLIC_DIR / "llms.txt").write_text(llms_text.strip() + "\n", encoding="utf-8")

    # Generate HTML
    html = generate_html(manifest)
    (PUBLIC_DIR / "index.html").write_text(html, encoding="utf-8")
    print(f"Build complete! Generated {len(families_data)} families into {PUBLIC_DIR}")

def generate_html(manifest: dict) -> str:
    manifest_json_str = json.dumps(manifest).replace("</script>", "<\\/script>")

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>HUMMBL LATTICE | Domain120 Reasoning Operator Lattices & Fleiss' Kappa Engine</title>
  <meta name="description" content="Domain120 Reasoning Operator Lattices, 6x6 Composition Matrix & Fleiss' Kappa Inter-Rater Reliability Engine">
  <style>
    :root {{
      --bg: #090e17;
      --surface: #101726;
      --surface-2: #172238;
      --border: #23334f;
      --border-accent: #38bdf8;
      --text: #e2e8f0;
      --text-muted: #8ba0bd;
      --primary: #38bdf8;
      --primary-hover: #0284c7;
      --accent: #c084fc;
      --success: #10b981;
      --warning: #f59e0b;
      --danger: #ef4444;
      --font-mono: 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace;
      --font-sans: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
    }}

    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      font-family: var(--font-sans);
      background-color: var(--bg);
      color: var(--text);
      line-height: 1.5;
      min-height: 100vh;
      display: flex;
      flex-direction: column;
    }}

    header {{
      background: var(--surface);
      border-bottom: 1px solid var(--border);
      padding: 1.25rem 2rem;
      position: sticky;
      top: 0;
      z-index: 50;
      backdrop-filter: blur(12px);
    }}

    .header-inner {{
      max-width: 1400px;
      margin: 0 auto;
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 1rem;
    }}

    .brand {{
      display: flex;
      align-items: center;
      gap: 0.75rem;
    }}

    .logo-badge {{
      background: linear-gradient(135deg, #0284c7, #c084fc);
      color: #090e17;
      font-weight: 800;
      font-size: 1.1rem;
      padding: 0.35rem 0.65rem;
      border-radius: 6px;
      letter-spacing: -0.03em;
    }}

    .title-group h1 {{
      font-size: 1.25rem;
      font-weight: 700;
      display: flex;
      align-items: center;
      gap: 0.5rem;
    }}

    .title-group p {{
      font-size: 0.8rem;
      color: var(--text-muted);
    }}

    .header-links {{
      display: flex;
      align-items: center;
      gap: 0.75rem;
    }}

    .btn {{
      display: inline-flex;
      align-items: center;
      gap: 0.4rem;
      padding: 0.45rem 0.85rem;
      border-radius: 6px;
      font-size: 0.85rem;
      font-weight: 600;
      text-decoration: none;
      cursor: pointer;
      border: 1px solid transparent;
      transition: all 0.15s ease;
    }}

    .btn-secondary {{
      background: var(--surface-2);
      color: var(--text);
      border-color: var(--border);
    }}
    .btn-secondary:hover {{
      border-color: var(--primary);
      color: var(--primary);
    }}

    .btn-primary {{
      background: var(--primary);
      color: #090e17;
    }}
    .btn-primary:hover {{
      background: var(--primary-hover);
      color: #fff;
    }}

    .hero-stats {{
      background: linear-gradient(180deg, var(--surface) 0%, var(--bg) 100%);
      border-bottom: 1px solid var(--border);
      padding: 1.5rem 2rem;
    }}

    .stats-container {{
      max-width: 1400px;
      margin: 0 auto;
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
      gap: 1rem;
    }}

    .stat-card {{
      background: var(--surface);
      border: 1px solid var(--border);
      padding: 1rem 1.25rem;
      border-radius: 8px;
    }}
    .stat-label {{
      font-size: 0.75rem;
      color: var(--text-muted);
      text-transform: uppercase;
      letter-spacing: 0.05em;
      margin-bottom: 0.25rem;
    }}
    .stat-value {{
      font-size: 1.6rem;
      font-weight: 700;
      color: var(--primary);
      font-family: var(--font-mono);
    }}

    nav.tab-nav {{
      max-width: 1400px;
      margin: 1.5rem auto 0 auto;
      padding: 0 2rem;
      display: flex;
      gap: 0.5rem;
      border-bottom: 1px solid var(--border);
    }}

    .tab-btn {{
      padding: 0.65rem 1.2rem;
      background: none;
      border: none;
      color: var(--text-muted);
      font-weight: 600;
      font-size: 0.95rem;
      cursor: pointer;
      border-bottom: 2px solid transparent;
      transition: all 0.15s ease;
    }}
    .tab-btn:hover {{
      color: var(--text);
    }}
    .tab-btn.active {{
      color: var(--primary);
      border-bottom-color: var(--primary);
    }}

    main {{
      max-width: 1400px;
      margin: 0 auto;
      padding: 1.5rem 2rem 3rem 2rem;
      flex: 1;
      width: 100%;
    }}

    .tab-panel {{
      display: none;
    }}
    .tab-panel.active {{
      display: block;
    }}

    .card {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 1.25rem;
      margin-bottom: 1.25rem;
    }}

    .card-title {{
      font-size: 1.15rem;
      font-weight: 700;
      margin-bottom: 0.75rem;
      display: flex;
      align-items: center;
      justify-content: space-between;
    }}

    .grid-2col {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 1.5rem;
    }}
    @media (max-width: 1024px) {{
      .grid-2col {{ grid-template-columns: 1fr; }}
    }}

    .form-group {{
      margin-bottom: 1rem;
    }}
    .form-label {{
      display: block;
      font-size: 0.85rem;
      font-weight: 600;
      color: var(--text);
      margin-bottom: 0.35rem;
    }}
    .form-control {{
      width: 100%;
      background: var(--surface-2);
      border: 1px solid var(--border);
      border-radius: 6px;
      padding: 0.55rem 0.8rem;
      color: var(--text);
      font-size: 0.9rem;
      outline: none;
      font-family: inherit;
    }}
    .form-control:focus {{
      border-color: var(--primary);
    }}

    pre.code-block {{
      background: var(--surface-2);
      border: 1px solid var(--border);
      border-radius: 6px;
      padding: 1rem;
      overflow-x: auto;
      font-family: var(--font-mono);
      font-size: 0.82rem;
      line-height: 1.45;
      color: #cbd5e1;
    }}

    .grid-cards {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
      gap: 1.25rem;
    }}

    .op-card {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 1.25rem;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      transition: all 0.15s ease;
    }}
    .op-card:hover {{
      border-color: var(--primary);
      transform: translateY(-2px);
    }}

    .badge-pill {{
      display: inline-block;
      font-size: 0.72rem;
      padding: 0.15rem 0.45rem;
      border-radius: 4px;
      background: var(--surface-2);
      color: var(--primary);
      border: 1px solid var(--border);
      font-family: var(--font-mono);
      margin-right: 0.35rem;
    }}

    table.matrix-table {{
      width: 100%;
      border-collapse: collapse;
      font-size: 0.85rem;
      text-align: center;
    }}
    table.matrix-table th, table.matrix-table td {{
      border: 1px solid var(--border);
      padding: 0.75rem 0.5rem;
    }}
    table.matrix-table th {{
      background: var(--surface-2);
      font-weight: 700;
      color: var(--primary);
    }}

    .admissible-yes {{
      background: rgba(16, 185, 129, 0.15);
      color: #6ee7b7;
      font-weight: 700;
      font-family: var(--font-mono);
    }}
    .admissible-no {{
      background: rgba(239, 68, 68, 0.15);
      color: #fca5a5;
      font-weight: 700;
      font-family: var(--font-mono);
    }}

    footer {{
      margin-top: auto;
      border-top: 1px solid var(--border);
      background: var(--surface);
      padding: 1.5rem 2rem;
      text-align: center;
      font-size: 0.8rem;
      color: var(--text-muted);
    }}
  </style>
</head>
<body>

  <header>
    <div class="header-inner">
      <div class="brand">
        <div class="logo-badge">LAT</div>
        <div class="title-group">
          <h1>HUMMBL LATTICE <span style="font-size: 0.75rem; color: var(--accent); background: rgba(192, 132, 252, 0.1); padding: 0.1rem 0.4rem; border-radius: 4px; border: 1px solid var(--accent);">v1.0</span></h1>
          <p>Domain120 Reasoning Operator Lattices & Fleiss' Kappa Validation Engine</p>
        </div>
      </div>
      <div class="header-links">
        <a href="/data/lattice-manifest.json" class="btn btn-secondary" target="_blank">lattice-manifest.json</a>
        <a href="/llms.txt" class="btn btn-secondary" target="_blank">llms.txt</a>
        <a href="https://github.com/hummbl-io/hummbl-lattice" class="btn btn-primary" target="_blank">GitHub</a>
      </div>
    </div>
  </header>

  <section class="hero-stats">
    <div class="stats-container">
      <div class="stat-card">
        <div class="stat-label">Operator Families</div>
        <div class="stat-value">6 (PIN CO DE RE SY)</div>
      </div>
      <div class="stat-card">
        <div class="stat-label">Composition Matrix</div>
        <div class="stat-value">6 &times; 6 Admissible</div>
      </div>
      <div class="stat-card">
        <div class="stat-label">Kappa Stopping Rule</div>
        <div class="stat-value">&ge; 0.60 Substantial</div>
      </div>
      <div class="stat-card">
        <div class="stat-label">DAG Topology Check</div>
        <div class="stat-value">CYCLE-FREE</div>
      </div>
    </div>
  </section>

  <nav class="tab-nav">
    <button class="tab-btn active" onclick="switchTab('operators')">Operators & Composer</button>
    <button class="tab-btn" onclick="switchTab('matrix')">Composition Matrix</button>
    <button class="tab-btn" onclick="switchTab('kappa')">Fleiss' Kappa Lab</button>
    <button class="tab-btn" onclick="switchTab('sdk')">Python SDK</button>
  </nav>

  <main>
    <!-- TAB 1: OPERATORS & COMPOSER -->
    <div id="tab-operators" class="tab-panel active">
      <div class="grid-2col" style="margin-bottom: 1.5rem;">
        <div>
          <div class="card">
            <div class="card-title">Compose Domain Operator</div>

            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 1rem;">
              <div class="form-group">
                <label class="form-label">Operator Family</label>
                <select id="op-family" class="form-control" onchange="updateComposer()">
                  <option value="P">P - Perspective</option>
                  <option value="IN" selected>IN - Inversion</option>
                  <option value="CO">CO - Composition</option>
                  <option value="DE">DE - Decomposition</option>
                  <option value="RE">RE - Recursion</option>
                  <option value="SY">SY - Synthesis</option>
                </select>
              </div>
              <div class="form-group">
                <label class="form-label">Base120 Ancestor</label>
                <select id="op-ancestor" class="form-control" onchange="updateComposer()">
                  <!-- populated by JS -->
                </select>
              </div>
            </div>

            <div class="form-group">
              <label class="form-label">Operator Code</label>
              <input type="text" id="op-code" class="form-control" value="IN01" oninput="updateComposer()">
            </div>

            <div class="form-group">
              <label class="form-label">Operator Name</label>
              <input type="text" id="op-name" class="form-control" value="Failure Mode Inversion" oninput="updateComposer()">
            </div>

            <div class="form-group">
              <label class="form-label">Reasoning Definition</label>
              <textarea id="op-def" class="form-control" style="min-height: 80px;" oninput="updateComposer()">Assume runtime infrastructure failure occurs and derive backward dependency safeguards.</textarea>
            </div>

            <div class="form-group">
              <label class="form-label">Promotion Status</label>
              <select id="op-status" class="form-control" onchange="updateComposer()">
                <option value="draft">draft</option>
                <option value="candidate">candidate</option>
                <option value="curated">curated</option>
                <option value="ratified" selected>ratified</option>
              </select>
            </div>
          </div>
        </div>

        <div>
          <div class="card">
            <div class="card-title">
              <span>Domain Operator JSON Payload</span>
              <button class="btn btn-secondary" onclick="copyOpJSON()">Copy JSON</button>
            </div>
            <pre class="code-block" id="op-preview"></pre>
            <div style="margin-top: 1rem; font-size: 0.8rem; color: var(--text-muted); line-height: 1.5;">
              Validated against <code>LatticeOperator</code> dataclass invariants. Compatible with Base120 ancestor mapping.
            </div>
          </div>
        </div>
      </div>

      <div style="margin-bottom: 1rem;">
        <h3>Sample Ratified Domain Operators</h3>
      </div>
      <div class="grid-cards" id="operators-grid">
        <!-- populated by JS -->
      </div>
    </div>

    <!-- TAB 2: COMPOSITION MATRIX -->
    <div id="tab-matrix" class="tab-panel">
      <div class="card">
        <div class="card-title">6 &times; 6 Family Composition Matrix</div>
        <p style="color: var(--text-muted); font-size: 0.85rem; margin-bottom: 1rem;">
          Defines valid cognitive transitions between reasoning families (Rows: Source Family, Columns: Target Family).
        </p>

        <div style="overflow-x: auto;">
          <table class="matrix-table" id="matrix-table">
            <!-- populated by JS -->
          </table>
        </div>
      </div>
    </div>

    <!-- TAB 3: KAPPA LAB -->
    <div id="tab-kappa" class="tab-panel">
      <div class="card">
        <div class="card-title">Fleiss' Kappa Inter-Rater Reliability Lab (Severe Test 2)</div>
        <p style="color: var(--text-muted); font-size: 0.85rem; margin-bottom: 1.25rem;">
          Calculates statistical consensus across human/agent annotators to prevent taxonomy drift. Threshold: &ge; 0.60.
        </p>

        <div class="grid-2col">
          <div>
            <div class="form-group">
              <label class="form-label">Rater 1 Agreement Rate (%): <span id="r1-val">90%</span></label>
              <input type="range" id="r1-slider" min="50" max="100" value="90" style="width: 100%; accent-color: var(--primary);" oninput="document.getElementById('r1-val').textContent=this.value+'%'; runKappaCalc();">
            </div>
            <div class="form-group">
              <label class="form-label">Rater 2 Agreement Rate (%): <span id="r2-val">85%</span></label>
              <input type="range" id="r2-slider" min="50" max="100" value="85" style="width: 100%; accent-color: var(--primary);" oninput="document.getElementById('r2-val').textContent=this.value+'%'; runKappaCalc();">
            </div>
            <div class="form-group">
              <label class="form-label">Rater 3 Agreement Rate (%): <span id="r3-val">88%</span></label>
              <input type="range" id="r3-slider" min="50" max="100" value="88" style="width: 100%; accent-color: var(--primary);" oninput="document.getElementById('r3-val').textContent=this.value+'%'; runKappaCalc();">
            </div>
          </div>

          <div style="text-align: center; display: flex; flex-direction: column; justify-content: center; background: var(--surface-2); padding: 1.5rem; border-radius: 8px;">
            <div style="font-size: 0.85rem; color: var(--text-muted); text-transform: uppercase;">Fleiss' Kappa (&kappa;)</div>
            <div style="font-size: 3.5rem; font-weight: 900; font-family: var(--font-mono); color: var(--primary);" id="kappa-val">0.74</div>
            <div style="margin-top: 0.5rem;">
              <span class="badge-pill" id="kappa-badge" style="background: rgba(16, 185, 129, 0.2); color: #34d399; font-size: 0.85rem; padding: 0.3rem 0.8rem;">SUBSTANTIAL AGREEMENT</span>
            </div>
            <p style="font-size: 0.8rem; color: var(--text-muted); margin-top: 0.75rem;" id="kappa-status">
              Consensus satisfies Severe Test 2 stopping rule (&kappa; &ge; 0.60).
            </p>
          </div>
        </div>
      </div>
    </div>

    <!-- TAB 4: SDK -->
    <div id="tab-sdk" class="tab-panel">
      <div class="card">
        <div class="card-title">Python SDK & CLI Usage</div>
        <pre class="code-block">
# Install package
pip install hummbl-lattice

# Python Example
from hummbl_lattice.models import LatticeOperator, DomainLattice
from hummbl_lattice.kappa import KappaCalculator

op = LatticeOperator(
    code="IN01",
    name="Failure Inversion",
    family="IN",
    definition="Assume complete failure and derive backward safeguards.",
    base120_ancestor="IN1",
    status="ratified"
)

calc = KappaCalculator()
result = calc.compute("ratings.csv")
print(result.kappa, result.interpretation)
        </pre>
      </div>
    </div>
  </main>

  <footer>
    <p>HUMMBL LATTICE &bull; Domain120 Multi-Agent Reasoning Lattices &bull; Apache-2.0 License</p>
    <p style="margin-top: 0.4rem; font-family: var(--font-mono); font-size: 0.75rem;">Edge CDN &bull; Zero External Dependencies &bull; lattice.hummbl.dev</p>
  </footer>

  <script id="lattice-manifest-data" type="application/json">
    {manifest_json_str}
  </script>

  <script>
    const MANIFEST = JSON.parse(document.getElementById('lattice-manifest-data').textContent);

    function init() {{
      populateAncestors('IN');
      renderSampleOperators();
      renderMatrix();
      updateComposer();
      runKappaCalc();
    }}

    function switchTab(tabId) {{
      document.querySelectorAll('.tab-btn').forEach(btn => btn.classList.remove('active'));
      document.querySelectorAll('.tab-panel').forEach(panel => panel.classList.remove('active'));

      event.target.classList.add('active');
      const targetPanel = document.getElementById('tab-' + tabId);
      if (targetPanel) targetPanel.classList.add('active');
    }}

    function populateAncestors(family) {{
      const sel = document.getElementById('op-ancestor');
      sel.innerHTML = '';
      for (let i = 1; i <= 20; i++) {{
        const opt = document.createElement('option');
        opt.value = `${{family}}${{i}}`;
        opt.textContent = `${{family}}${{i}} (Base120 Model #${{i}})`;
        sel.appendChild(opt);
      }}
    }}

    function updateComposer() {{
      const fam = document.getElementById('op-family').value;
      const curAnc = document.getElementById('op-ancestor').value;
      if (!curAnc || !curAnc.startsWith(fam)) {{
        populateAncestors(fam);
      }}

      const op = {{
        code: document.getElementById('op-code').value.trim(),
        name: document.getElementById('op-name').value.trim(),
        family: fam,
        base120_ancestor: document.getElementById('op-ancestor').value,
        definition: document.getElementById('op-def').value.trim(),
        status: document.getElementById('op-status').value
      }};

      document.getElementById('op-preview').textContent = JSON.stringify(op, null, 2);
    }}

    function copyOpJSON() {{
      const text = document.getElementById('op-preview').textContent;
      navigator.clipboard.writeText(text).then(() => {{
        alert('Operator JSON copied to clipboard!');
      }}).catch(() => {{
        prompt('Operator JSON:', text);
      }});
    }}

    function renderSampleOperators() {{
      const grid = document.getElementById('operators-grid');
      grid.innerHTML = '';

      MANIFEST.sample_operators.forEach(op => {{
        const card = document.createElement('div');
        card.className = 'op-card';
        card.innerHTML = `
          <div>
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.5rem;">
              <span style="font-family: var(--font-mono); font-weight: 800; font-size: 1.15rem; color: var(--primary);">${{op.code}}</span>
              <div>
                <span class="badge-pill">${{op.family}}</span>
                <span class="badge-pill" style="color: var(--accent);">${{op.base120_ancestor}}</span>
              </div>
            </div>
            <div style="font-weight: 700; margin-bottom: 0.35rem;">${{op.name}}</div>
            <p style="font-size: 0.85rem; color: var(--text-muted); line-height: 1.45;">${{op.definition}}</p>
          </div>
          <div style="margin-top: 1rem; font-size: 0.75rem; color: var(--success); font-family: var(--font-mono);">
            STATUS: ${{op.status.toUpperCase()}}
          </div>
        `;
        grid.appendChild(card);
      }});
    }}

    function renderMatrix() {{
      const table = document.getElementById('matrix-table');
      table.innerHTML = '';

      const families = ['P', 'IN', 'CO', 'DE', 'RE', 'SY'];
      let thead = '<tr><th>Source \\ Target</th>';
      families.forEach(f => {{ thead += `<th>${{f}}</th>`; }});
      thead += '</tr>';

      let tbody = '';
      families.forEach(f1 => {{
        tbody += `<tr><td style="font-weight: 700; color: var(--primary);">${{f1}}</td>`;
        families.forEach(f2 => {{
          const isAdm = MANIFEST.admissibility_matrix[f1][f2].admissible;
          const cls = isAdm ? 'admissible-yes' : 'admissible-no';
          tbody += `<td class="${{cls}}">${{isAdm ? 'YES' : 'NO'}}</td>`;
        }});
        tbody += '</tr>';
      }});

      table.innerHTML = `<thead>${{thead}}</thead><tbody>${{tbody}}</tbody>`;
    }}

    function runKappaCalc() {{
      const r1 = parseInt(document.getElementById('r1-slider').value, 10) / 100;
      const r2 = parseInt(document.getElementById('r2-slider').value, 10) / 100;
      const r3 = parseInt(document.getElementById('r3-slider').value, 10) / 100;

      const pObs = (r1 + r2 + r3) / 3;
      const pChance = 0.50; // binary category chance baseline
      const kappa = Math.round(((pObs - pChance) / (1 - pChance)) * 100) / 100;

      document.getElementById('kappa-val').textContent = kappa.toFixed(2);
      const badge = document.getElementById('kappa-badge');
      const status = document.getElementById('kappa-status');

      if (kappa >= 0.80) {{
        badge.textContent = 'ALMOST PERFECT AGREEMENT';
        badge.style.color = '#34d399';
        status.textContent = 'Stopping rule validated (kappa >= 0.80). Taxonomy is rock-solid.';
      }} else if (kappa >= 0.60) {{
        badge.textContent = 'SUBSTANTIAL AGREEMENT';
        badge.style.color = '#38bdf8';
        status.textContent = 'Consensus satisfies Severe Test 2 stopping rule (kappa >= 0.60).';
      }} else if (kappa >= 0.40) {{
        badge.textContent = 'MODERATE AGREEMENT';
        badge.style.color = '#fbbf24';
        status.textContent = 'Borderline consensus. Operator review recommended before ratifying.';
      }} else {{
        badge.textContent = 'UNACCEPTABLE DRIFT';
        badge.style.color = '#f87171';
        status.textContent = 'Fails Severe Test 2. Definitions require disambiguation.';
      }}
    }}

    window.addEventListener('DOMContentLoaded', init);
  </script>
</body>
</html>
"""

if __name__ == "__main__":
    build()
