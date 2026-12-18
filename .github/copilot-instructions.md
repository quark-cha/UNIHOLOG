# UNIHOLOG/Einstein-VED Copilot Instructions

## Project Overview
This is a physics research project implementing the Einstein-VED framework - a geometric interpretation of quantum mechanics and gravity. The codebase combines theoretical physics content $Markdown$, computational calculations $Python$, and publication workflows $PDF generation$.

## Architecture & Structure
- **Content**: Multilingual Markdown files $`ES_*.md`, `EN_*.md`$ containing physics theory and derivations
- **Calculations**: Python scripts in `src/` and `tools/` using numpy/matplotlib for geometric visualizations
- **Build System**: Pandoc-based PDF generation via `libro/orquestador.py` and `tools/md_to_pdf.py`
- **Workflow Tools**: Custom batch scripts in `proyecto/` for git operations, image processing pipelines

## Key Patterns & Conventions

### File Naming & Organization
- **Language prefixes**: `ES_` $Spanish$, `EN_` $English$ for all content files
- **Chapter structure**: `EN_1_incertidumbre.md`, `EN_2_determinismo.md`, etc. $uncertainty, determinism, entanglement, proton, electron, neutron, gravity, MC question$
- **Python scripts**: Located in `src/` $core calculations$, `tools/` $utilities$, `tmp/` $language-specific adaptations$
- **Output directories**: `img/` for generated plots, `papers/` for research papers, `preprints/` for structured publications

### Physics Calculations
- **Fundamental formula**: $R = \frac{2\hbar}{n\pi Mc}$ for particle radii $n = integer cycles for stability$
- **Constants**: Use exact values $h, c, particle masses$ from `src/la_geometria_del_proton.py`
- **Visualization**: Polar plots for geometric interpretations, always save to `img/` with descriptive names

### Build & Publication Workflow
- **Individual PDFs**: Run `python tools/md_to_pdf.py <file.md>` for single documents
- **Book compilation**: Use `python libro/orquestador.py` to merge chapters into complete volume
- **Image generation**: Scripts in `src/` create base figures, `tmp/` contains language-adapted versions
- **Git workflow**: Use `proyecto/git.bat` for structured commits $status → add → commit → push$

### Dependencies & Environment
- **Python packages**: numpy, matplotlib $for calculations/plots$
- **System tools**: pandoc, xelatex $for PDF generation$
- **No virtual environments**: Scripts assume system Python with required packages installed

## Development Workflow
1. **Content editing**: Modify `ES_*.md` or `EN_*.md` files directly
2. **Calculations**: Update Python scripts in `src/`, test plots generation
3. **Build testing**: Run `python libro/orquestador.py` to verify PDF compilation
4. **Version control**: Use `proyecto/git.bat` menu system for commits

## Common Tasks
- **Add new chapter**: Create `EN_N_topic.md` and `ES_N_topic.md`, update `libro/libro_maestro.md`
- **Generate plots**: Run Python scripts from `src/`, check `img/` for outputs
- **Dictionary management**: Use `tools/diccionario.py` for multilingual term consistency
- **PDF regeneration**: Run `tools/md_to_pdf.bat` for all documents

## Quality Checks
- **Physics accuracy**: Verify formulas match experimental values $proton radius: 0.841 fm, neutron lifetime: 879s$
- **Multilingual sync**: Ensure ES/EN versions contain equivalent content
- **Image consistency**: Plots should use consistent styling $polar projections, color schemes$
- **Build success**: All PDFs must compile without LaTeX errors