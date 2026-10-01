#!/usr/bin/env python3
"""
XMUM Beamer Deck Helper Script
Provides utilities to scaffold a new XMUM Beamer presentation deck
and package it into an Overleaf-ready ZIP archive.
"""

import argparse
import os
import shutil
import zipfile
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
TEMPLATES_DIR = SKILL_DIR / "templates"

BOILERPLATE_TEX = r"""% !TeX program = xelatex
\documentclass[aspectratio=169,11pt]{ctexbeamer}

\usepackage[T1]{fontenc}
\usepackage{xmum_beamer}
\usepackage{booktabs}
\usepackage{listings}

% --- Code Highlighting Setup ---
\lstset{
    basicstyle=\ttfamily\footnotesize,
    keywordstyle=\color{blue!80!black}\bfseries,
    commentstyle=\color{green!50!black}\itshape,
    stringstyle=\color{red!70!black},
    numbers=left,
    numberstyle=\tiny\color{gray},
    stepnumber=1,
    numbersep=8pt,
    backgroundcolor=\color{gray!5},
    frame=single,
    framerule=0.5pt,
    rulecolor=\color{gray!30},
    tabsize=4,
    showspaces=false,
    showstringspaces=false,
    breaklines=true
}

% --- Metadata ---
\title[__SHORT_TITLE__]{__FULL_TITLE__}
\subtitle{__SUBTITLE__}
\author[__AUTHOR_SHORT__]{__AUTHOR_FULL__}
\institute[XMUM]{Xiamen University Malaysia}
\date{\today}

\begin{document}

% --- Global Theme Configuration ---
\XMUMSetLogoPath{logo}
\XMUMSetBackgroundImage{xmum_building_blue.png}
\XMUMSetBackgroundOpacity{0.10}
__LANG_MACRO__

% --- Title Frame ---
\XMUMTitleFrame

% --- Table of Contents ---
\begin{frame}{Outline}
    \tableofcontents[hideallsubsections]
\end{frame}

% ==========================================
\section{Background \& Motivation}
% ==========================================

\begin{frame}{Background \& Problem Statement}
    \begin{columns}[T]
        \begin{column}{0.48\textwidth}
            \textbf{Current Challenges}
            \begin{itemize}
                \item Rapid growth in data complexity and dimensional scale.
                \item Real-time latency requirements in downstream systems.
                \item Traditional approaches fail under resource constraints.
            \end{itemize}
        \end{column}
        \begin{column}{0.48\textwidth}
            \begin{block}{Research Objective}
                Develop a scalable, high-throughput framework tailored for enterprise benchmarks.
            \end{block}
            \begin{alertblock}{Key Target}
                Achieve sub-second latency while keeping accuracy loss below $1.5\%$.
            \end{alertblock}
        \end{column}
    \end{columns}
\end{frame}

% ==========================================
\section{Methodology \& Architecture}
% ==========================================

\begin{frame}[fragile]{System Architecture \& Core Logic}
    \begin{columns}[T]
        \begin{column}{0.52\textwidth}
            \begin{lstlisting}[language=Python]
import numpy as np

def batch_vectorized_opt(X, W, Y, lr=0.01):
    \"\"\"Vectorized gradient update step\"\"\"
    preds = np.dot(X, W)
    grad = np.dot(X.T, (preds - Y)) / len(X)
    return W - lr * grad
            \end{lstlisting}
        \end{column}
        \begin{column}{0.44\textwidth}
            \textbf{Mathematical Formulation:}
            \[
                \mathcal{L}(\mathbf{W}) = \frac{1}{2N} \|\mathbf{X}\mathbf{W} - \mathbf{Y}\|_2^2 + \lambda \|\mathbf{W}\|_2^2
            \]
            \begin{itemize}
                \item Vectorized NumPy matrix operations.
                \item Time complexity reduced to $\mathcal{O}(Nd)$.
            \end{itemize}
        \end{column}
    \end{columns}
\end{frame}

% ==========================================
\section{Experimental Results}
% ==========================================

\begin{frame}{Benchmark Evaluation}
    \begin{table}
        \centering
        \begin{tabular}{lccc}
            \toprule
            \textbf{Model / Baseline} & \textbf{Accuracy (\%)} & \textbf{Latency (ms)} & \textbf{Memory (MB)} \\
            \midrule
            Baseline Vanilla            & $88.42$                  & $142.5$                 & $420$                  \\
            Optimized Vectorized        & $\mathbf{94.18}$       & $\mathbf{28.4}$       & $\mathbf{185}$       \\
            State-of-the-Art (SOTA)     & $93.85$                  & $45.1$                  & $210$                  \\
            \bottomrule
        \end{tabular}
        \caption{Performance comparison across test sets.}
    \end{table}
\end{frame}

% ==========================================
\section{Conclusion \& Outlook}
% ==========================================

\begin{frame}[nobg]{Summary \& Future Work}
    \begin{itemize}
        \item Successfully validated the pipeline on academic and production datasets.
        \item Achieved $5\times$ speedup via memory-aligned vectorization.
        \item Future plan: Extend to distributed streaming with automated fault tolerance.
    \end{itemize}
    
    \vspace{1em}
    \begin{center}
        \Huge \textbf{\color{blue!70!black}Thank You!} \\
        \vspace{0.5em}
        \large \textit{Questions \& Answers}
    \end{center}
\end{frame}

\end{document}
"""

def scaffold_deck(dest_dir: Path, title: str, author: str, lang: str):
    dest_dir.mkdir(parents=True, exist_ok=True)
    
    # 1. Copy xmum_beamer.sty
    sty_src = TEMPLATES_DIR / "xmum_beamer.sty"
    if sty_src.exists():
        shutil.copy2(sty_src, dest_dir / "xmum_beamer.sty")
    else:
        raise FileNotFoundError(f"Template style not found at {sty_src}")

    # 2. Copy logo/ folder
    logo_src = TEMPLATES_DIR / "logo"
    logo_dst = dest_dir / "logo"
    if logo_src.exists():
        if logo_dst.exists():
            shutil.rmtree(logo_dst)
        shutil.copytree(logo_src, logo_dst)
    else:
        raise FileNotFoundError(f"Logo assets not found at {logo_src}")

    # 3. Create main.tex via simple string replacement
    lang_macro = r"\XMUMSetLanguageChinese" if lang == "zh" else r"\XMUMSetLanguageEnglish"
    author_short = author.split()[0] if author else "Author"
    
    content = BOILERPLATE_TEX
    content = content.replace("__SHORT_TITLE__", title[:20])
    content = content.replace("__FULL_TITLE__", title)
    content = content.replace("__SUBTITLE__", "Course Project / Academic Seminar Presentation")
    content = content.replace("__AUTHOR_SHORT__", author_short)
    content = content.replace("__AUTHOR_FULL__", author or "Xiong Peicheng (熊培诚)")
    content = content.replace("__LANG_MACRO__", lang_macro)

    main_tex = dest_dir / "main.tex"
    if not main_tex.exists():
        main_tex.write_text(content, encoding="utf-8")
        print(f"Created {main_tex}")
    else:
        print(f"Existing {main_tex} preserved.")

    print(f"Successfully scaffolded XMUM Beamer deck at: {dest_dir.resolve()}")


def package_for_overleaf(source_dir: Path, output_zip: Path):
    if not source_dir.exists():
        raise FileNotFoundError(f"Source directory does not exist: {source_dir}")

    ignore_exts = {".aux", ".log", ".nav", ".out", ".snm", ".toc", ".vrb", ".synctex.gz", ".fls", ".fdb_latexmk"}
    
    with zipfile.ZipFile(output_zip, "w", zipfile.ZIP_DEFLATED) as zf:
        for root, dirs, files in os.walk(source_dir):
            for file in files:
                ext = Path(file).suffix.lower()
                if ext in ignore_exts:
                    continue
                file_path = Path(root) / file
                rel_path = file_path.relative_to(source_dir)
                zf.write(file_path, arcname=rel_path)

    print(f"Created Overleaf-ready ZIP archive: {output_zip.resolve()}")


def main():
    parser = argparse.ArgumentParser(description="XMUM Beamer Deck Helper")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # init
    init_parser = subparsers.add_parser("init", help="Scaffold a new presentation deck folder")
    init_parser.add_argument("--dest", required=True, type=Path, help="Target directory for the deck")
    init_parser.add_argument("--title", default="XMUM Academic Presentation", help="Title of presentation")
    init_parser.add_argument("--author", default="熊培诚 (xbeeear)", help="Author name")
    init_parser.add_argument("--lang", choices=["en", "zh"], default="en", help="Language setting")

    # package
    pack_parser = subparsers.add_parser("package", help="Package deck into Overleaf-ready ZIP")
    pack_parser.add_argument("--dir", required=True, type=Path, help="Source deck directory")
    pack_parser.add_argument("--output", required=True, type=Path, help="Output ZIP path")

    args = parser.parse_args()

    if args.command == "init":
        scaffold_deck(args.dest, args.title, args.author, args.lang)
    elif args.command == "package":
        package_for_overleaf(args.dir, args.output)


if __name__ == "__main__":
    main()
