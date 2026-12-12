# Scientific methods and assumptions

This document records how to interpret the educational outputs in ProteoBuild. It is not a validation report or a substitute for experimental data.

## Amino-acid sequence summaries

The sequence editor recognizes the 20 standard amino-acid one-letter codes. The embedded amino-acid table supplies residue names, broad residue classes, and Kyte–Doolittle hydropathy values.

- **Length** is the number of accepted amino-acid residues in the sequence.
- **Residue-class composition** counts residues using the categories encoded in the application.
- **Mean hydropathy / GRAVY** is the arithmetic mean of the embedded Kyte–Doolittle values across the sequence.
- **Hydropathy profile** uses a moving window (up to nine residues) and reports the mean hydropathy within each window.
- **Approximate net charge** sums simplified residue charge contributions. It is a teaching estimate, not a pH-dependent titration calculation; residue-specific pKa values, termini, solvent exposure, and structural context are not fully modeled.

## Variant explorer

The variant cases are hand-curated educational examples. The sequence comparison highlights the encoded substitution, deletion, or insertion and presents a short mechanism summary with external references.

The examples are not a comprehensive database. The app does not independently validate all transcript/protein accession versions, infer pathogenicity, or provide individualized clinical interpretation. Users should consult the linked source records and qualified clinical resources for current variant interpretation.

## Secondary structure and 3D display

The secondary-structure lesson is conceptual. The folding animation blends a randomized chain into a fixed idealized teaching model. It does not calculate folding pathways, molecular forces, conformational ensembles, or native structure.

The 3D structure viewer uses 3Dmol.js to display a user-selected PDB, ENT, or CIF file. Rendering a file does not validate its biological relevance, experimental quality, or completeness.

## Stability lab

The temperature, pH, and salt controls feed a simple illustrative formula. Its score is not derived from a thermodynamic model, experimental measurement, or sequence-specific prediction. It should only be used to demonstrate that environmental conditions can influence protein stability.

## Interaction heuristics

Potential salt-bridge and disulfide suggestions are based on simple sequence heuristics. They do not account for three-dimensional distance, orientation, protonation state, redox environment, or solvent accessibility. A suggested interaction must not be interpreted as an observed interaction.

## Appropriate use

ProteoBuild is intended for teaching and exploration. It is not intended for diagnosis, treatment decisions, clinical risk assessment, protein engineering decisions, or research conclusions without independent validation.
