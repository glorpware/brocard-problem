"""Tests for scripts/latex_to_md.py, the LaTeX to bare-bones Markdown converter."""

# --- Imports --- #
import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "latex_to_md.py"

PAPER = r"""
\documentclass{amsart}
\newtheorem{theorem}{Theorem}[section]
\newtheorem{lemma}[theorem]{Lemma}
\newtheorem*{claim*}{Claim}
\numberwithin{equation}{section}
\newcommand{\R}{\mathbb{R}}
\newcommand{\norm}[2][2]{\|#2\|_{#1}}
\DeclareMathOperator{\Li}{Li}
\title{A Test \\ Paper}
\author{Ada Lovelace \\ Analytical Engine Society \and Alan Turing}
\begin{document}
\begin{abstract}
We test the converter.
\end{abstract}
\maketitle
\section{Introduction}\label{sec:intro}
Here is a sentence % with a comment
that continues.
%
And still the same paragraph, citing \cite{knuth, lamport}.
\begin{theorem}[Main]\label{thm:main}
For $x \in \R$ we have $\norm{x} = \norm[1]{x}$ and
\begin{equation}\label{eq:one}
\Li(x) \ge 0.
\end{equation}
\end{theorem}
\begin{lemma}\label{lem:two}
By Theorem~\ref{thm:main} and \eqref{eq:one}, see Section~\ref{sec:intro}.
\end{lemma}
\begin{claim*}
Unnumbered.
\end{claim*}
\begin{proof}
Obvious.$\\$Done.
\end{proof}
\begin{figure}
\includegraphics{plot.pdf}
\caption{A plot.}\label{fig:plot}
\end{figure}
\section{Second}
\begin{align}
a &= b \label{eq:a}\\
c &= d \nonumber\\
e &= f
\end{align}
See Figure~\ref{fig:plot} and (\ref{eq:a}).
\begin{itemize}
\item first
\item second
\end{itemize}
\section*{Acknowledgments}
We thank everyone.
\appendix
\section{Extra}
\begin{lemma}
In the appendix.
\end{lemma}
\begin{thebibliography}{9}
\bibitem{knuth} D. Knuth, \emph{The \TeX book}, 1984.
\bibitem{lamport} L. Lamport, \LaTeX, 1986.
\end{thebibliography}
\end{document}
"""


def run(source: Path, out: Path, *extra: str) -> subprocess.CompletedProcess[str]:
    """Run the converter on a source folder."""
    return subprocess.run(
        [sys.executable, "-I", str(SCRIPT), str(source), str(out), *extra],
        capture_output=True,
        text=True,
        check=False,
    )


################################################################
def test_paper_keeps_words_formulas_and_numbers(tmp_path: Path) -> None:
    """Headings, theorems, equations, references and citations come out numbered."""
    source = tmp_path / "src"
    source.mkdir()
    (source / "paper.tex").write_text(PAPER, encoding="utf-8")
    out = tmp_path / "paper.md"
    result = run(source, out, "--source-label", "Source: test.")
    assert result.returncode == 0, result.stderr
    assert result.stderr == ""
    md = out.read_text(encoding="utf-8")
    assert md.startswith("# A Test Paper\n\nAda Lovelace, Alan Turing\n\nSource: test.")
    assert "Analytical Engine" not in md
    assert "**Abstract.** We test the converter." in md
    assert "## 1 Introduction" in md
    assert "Here is a sentence that continues. And still the same paragraph" in md
    assert "citing [1, 2]." in md
    assert "**Theorem 1.1** (Main). For $x \\in \\mathbb{R}$" in md
    assert "$\\|x\\|_{2} = \\|x\\|_{1}$" in md
    assert "$$\\operatorname{Li}(x) \\ge 0. \\tag{1.1}$$" in md
    assert "**Lemma 1.2**. By Theorem 1.1 and (1.1), see Section 1." in md
    assert "**Claim**. Unnumbered." in md
    assert "*Proof.* Obvious.$\\\\$Done. ∎" in md
    assert "*Figure 1: A plot.*" in md
    assert "plot.pdf" not in md
    assert "a &= b \\tag{2.1}" in md
    assert "c &= d \\\\ e &= f \\tag{2.2}" in md
    assert "See Figure 1 and (2.1)." in md
    assert "- first\n- second" in md
    assert "thank" not in md
    assert "## A Extra" in md
    assert "**Lemma A.1**. In the appendix." in md
    assert "[1] D. Knuth, The TeX book, 1984.\n[2] L. Lamport, LaTeX, 1986." in md


################################################################
def test_inputs_are_inlined_only_from_inside_the_source(tmp_path: Path) -> None:
    """\\input pulls in files from the source folder but never from outside it."""
    source = tmp_path / "src"
    (source / "sections").mkdir(parents=True)
    (tmp_path / "secret.tex").write_text("OUTSIDE", encoding="utf-8")
    (source / "sections" / "intro.tex").write_text("INSIDE text.", encoding="utf-8")
    (source / "main.tex").write_text(
        "\\documentclass{article}\\begin{document}"
        "\\input{sections/intro}\\input{../secret}\\end{document}",
        encoding="utf-8",
    )
    out = tmp_path / "out.md"
    result = run(source, out, "--title", "Fallback")
    assert result.returncode == 0, result.stderr
    md = out.read_text(encoding="utf-8")
    assert md.startswith("# Fallback\n")
    assert "INSIDE text." in md
    assert "OUTSIDE" not in md


################################################################
def test_restyled_counters_and_starred_environments(tmp_path: Path) -> None:
    """Lettered theorem counters print as letters; starred names stay unnumbered."""
    source = tmp_path / "src"
    source.mkdir()
    (source / "main.tex").write_text(
        "\\documentclass{article}\n"
        "\\newtheorem{letterthm}{Theorem}\n"
        "\\renewcommand{\\theletterthm}{\\Alph{letterthm}}\n"
        "\\newtheorem{prp}{Proposition}\n\\newtheorem*{prp*}{Proposition}\n"
        "\\newcounter{lc}[section]\n\\newtheorem{lem}[lc]{Lemma}\n"
        "\\begin{document}\n\\begin{letterthm}A.\\end{letterthm}\n"
        "\\begin{prp*}B.\\end{prp*}\n\\begin{prp}C.\\end{prp}\n"
        "\\section{S}\\begin{lem}D.\\end{lem}\n\\end{document}\n",
        encoding="utf-8",
    )
    out = tmp_path / "out.md"
    assert run(source, out).returncode == 0
    md = out.read_text(encoding="utf-8")
    assert "**Theorem A**. A." in md
    assert "**Proposition**. B." in md
    assert "**Proposition 1**. C." in md
    assert "**Lemma 1.1**. D." in md


MACROS = r"""
\documentclass{amsart}
\newtheorem{lemma}{Lemma}[section]
\DeclarePairedDelimiter{\abs}{\lvert}{\rvert}
\newkeycommand\funcB[q=d,m=m][1]{B_{\commandkey{q},\commandkey{m}}(#1)}
\renewcommand{\mod}[1]{{\ifmmode\text{ (mod~$#1$)}\else (mod~$#1$)\fi}}
\newcommand{\wrap}[1]{\lvert#1}
\DeclareMathOperator{\F2}{\mathbb{F}_2}
\newconstantfamily{abcon}{symbol=c}
\NewDocumentCommand{\odd}{m}{#1}
\begin{document}
\section{Start}
\section{Middle}\label{sec:middle}
\begin{lemma}\label{lem:a}
$\abs{x} + \abs*{y} = \funcB{x} + \funcB[q=p]{y}$, $a \equiv b \mod{q}$,
$\wrap{t}$, $\dim_{\F2} V$, $\Cl[abcon]{one} < \Cr{one}$.
\end{lemma}
\begin{enumerate}[label=(\roman*)]
\item\label{it:first} first
\item second
\end{enumerate}
By Lemma $\ref{lem:a}$, \cref{lem:a}, \cref{sec:middle} and item~\ref{it:first}
\cite{bs}.
\begin{tabular}{cc}
\multicolumn{2}{c}{Wide} \\ \cline{1-2}
a & b
\end{tabular}
\begin{bibdiv}
\begin{biblist}
\bib{bs}{article}{
   author={Boneh, Dan},
   title={Forms},
   book={series={Contemp. Math.}, volume={324}},
   date={2003},
}
\end{biblist}
\end{bibdiv}
\end{document}
"""


################################################################
def test_macros_references_lists_tables_and_amsrefs(tmp_path: Path) -> None:
    """Defects found in review: each of these came out wrong before."""
    source = tmp_path / "src"
    source.mkdir()
    (source / "main.tex").write_text(MACROS, encoding="utf-8")
    out = tmp_path / "out.md"
    result = run(source, out, "--authors", "Given Author")
    assert result.returncode == 0, result.stderr
    assert "definition not understood: \\NewDocumentCommand \\odd" in result.stderr
    md = out.read_text(encoding="utf-8")
    assert md.startswith("Given Author\n\n")
    assert "**Lemma 2.1**." in md
    assert "\\lvert x\\rvert + \\left\\lvert y \\right\\rvert" in md
    assert "B_{d,m}(x) + B_{p,m}(y)" in md
    assert "a \\equiv b {\\text{ (mod~q)}}" in md
    assert "\\lvert t" in md
    assert "\\lvertt" not in md
    assert "\\dim_{\\operatorname{\\mathbb{F}_2}} V" in md
    assert "c_{1} < c_{1}" in md
    assert "(i) first\n(ii) second" in md
    assert "By Lemma $2.1$, Lemma 2.1, Section 2 and item (i) [1]." in md
    assert "Wide\na | b" in md
    assert "[1] Dan Boneh, Forms, Contemp. Math., 324, (2003)." in md


################################################################
def test_a_folder_without_one_main_file_is_refused(tmp_path: Path) -> None:
    """No \\documentclass file means no output and a clear message."""
    (tmp_path / "src").mkdir()
    out = tmp_path / "out.md"
    result = run(tmp_path / "src", out)
    assert result.returncode != 0
    assert "expected one main .tex file" in result.stderr
    assert not out.exists()
