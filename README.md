# Bioinformatics Methods Library

Bioinformatics Methods Library (BML) is a curated collection of open-access PDF documents covering core methods in data analysis and modelling for bioinformatics and computational biology.

The repository is designed as a static, lightweight reference library: all documents are served as plain PDFs, with viewing and navigation handled entirely by the user’s browser.

BML is maintained as a structured, pedagogical archive of foundational quantitative methods frequently used in bioinformatics practice.

## Scope and Inclusion Criteria

BML collects open-access PDF documents covering **core methods in data analysis and modelling relevant to bioinformatics and computational biology**.

The aim is to provide a minimal, pedagogical reference for widely used quantitative techniques, with emphasis on clarity, conceptual understanding, and methodological relevance.

### What belongs in BML

Documents included in this library should satisfy the following principles:

-   **Pedagogical focus**\
    Each PDF should primarily explain a method in a clear and instructional manner rather than present novel research results.

-   **Core methodology**\
    Topics should be foundational and broadly applicable within bioinformatics (e.g. linear models, hypothesis testing, enrichment analysis, clustering, regression, probabilistic modelling).

-   **Methodological relevance**\
    Methods should be regularly used in bioinformatics, computational biology, or quantitative life sciences research.

-   **Open availability**\
    Only documents that are freely accessible and legally redistributable (e.g. open-access or openly licensed) are included.

-   **Clarity and structure**\
    The library prioritises concise, well-structured explanations over exhaustive coverage or highly specialised techniques.

### What does *not* belong in BML

To keep the collection focused, the following are generally excluded:

-   Research papers whose primary purpose is novelty rather than explanation
-   Highly specialised or niche techniques without broad methodological relevance
-   Pure software documentation without methodological depth
-   Non-redistributable or copyrighted material

## Organisational Principle

Methods are categorised by their **primary methodological objective**, not by all mathematical components involved. Many techniques naturally draw from multiple paradigms.

The library is organised around three methodological pillars:

-   **Statistical Inference** — modelling and reasoning under uncertainty\
-   **Machine Learning** — data-driven prediction and representation learning\
-   **Deterministic Modelling** — mechanistic and equation-based modelling

Combinations of these form the domain of **Hybrid Modelling**.

## Feedback and Suggestions

BML is a curated personal project.

If you would like to suggest a document for inclusion, you may open a GitHub Issue including:

-   A direct link to the PDF\
-   A short explanation of why the document provides a clear and pedagogical treatment of a core method\
-   The license or confirmation that the document is openly accessible

All suggestions are reviewed individually. Inclusion decisions are based on clarity, relevance, and licensing status.

## Licensing and Concerns

If you have concerns regarding:

-   Licensing or copyright status\
-   The placement of a document within the directory structure\
-   Whether a document meets the stated inclusion criteria

please open a GitHub Issue describing the concern clearly and including any relevant documentation.

Documents found to violate licensing terms or fall outside the defined scope will be corrected or removed as appropriate.

## Run Website Locally

You can serve the site using Python’s built-in HTTP server.

### Bash (Linux / macOS / Git Bash)

``` bash
python3 -m http.server 8000
```

Visit:

<http://127.0.0.1:8000/>

Hard reload browser tab:

-   **Ctrl + Shift + R**

------------------------------------------------------------------------

### PowerShell (Windows)

``` powershell
python -m http.server 8000
# or, if required:
python3 -m http.server 8000
```

Visit:

<http://127.0.0.1:8000/>

Hard reload browser tab:

-   **Ctrl + F5** (or **Ctrl + Shift + R** in most browsers)
