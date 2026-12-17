# Dependencies

The [paper](paper/main.tex) starts from the usual compact Lane–Emden polytrope. All orbit and response estimates are derived there. These use ordinary differential equations, the implicit function theorem, divided differences, integration by parts, preservation of Hamiltonian phase volume and elementary measure estimates. The existence of a solution on the time window and the stated support bound are assumptions in the application. The proofs use no numerical input, earlier project theorem, spectral exclusion or apsidal monotonicity conjecture.

The six references in the manuscript supply context. Their titles, author lists and preprint identifiers were checked on the linked arXiv records. The stellar target and limits of the analysis are specified in [the contract](notes/CONTRACT.md). The numerical Lane–Emden ODE helper was copied from the neighboring distant packet. The copy is included so no prior path is needed.

The scripts use Python 3.10, NumPy, SciPy and SymPy. The runner also uses a POSIX shell, shasum, pdfLaTeX and Poppler. A document build uses only the LaTeX source. A strict reproduction checks the logs as well as extracted text. No run of the nonlinear evolution is part of the evidence.
