# Workflow Documentation Generator using LLaMA 3

Automatically generate clear, structured documentation for bioinformatics workflows (Nextflow/WDL) using **LLaMA 3**. This project demonstrates how to integrate a large language model to document complex pipelines for reproducibility and team collaboration.

---

## **Features**

* Parse workflow scripts (Nextflow/WDL)
* Extract process names, inputs, outputs, and tools
* Generate concise descriptions for each step
* Create simple text-based data flow diagrams
* Fully reproducible and GitHub-ready

---

## **Repo Structure**

```
workflow-doc-gen-llama3/
│
├── README.md                 # Project overview
├── requirements.txt          # Python dependencies
├── example_workflow.nf       # Sample Nextflow workflow
├── generate_docs.py          # Python script to generate docs
├── docs/                     # Folder to save generated documentation
│   └── example_workflow.md
└── .gitignore
```

---

## **Installation**

1. Clone the repository:

```bash
git clone https://github.com/yourusername/workflow-doc-gen-llama3.git
cd workflow-doc-gen-llama3
```

2. Install Python dependencies:

```bash
pip install -r requirements.txt
```

3. Make sure **Ollama CLI** is installed and `llama3:latest` is available:

```bash
ollama list
```

---

## **Usage**

1. Place your workflow script in the repo (Nextflow `.nf` or WDL `.wdl`).
2. Run the documentation generator:

```bash
python generate_docs.py
```

3. The generated documentation will be saved in the `docs/` folder:

```
docs/example_workflow.md
```

---

## **Example Output**

```
Workflow Name: RNA-seq Preprocessing Pipeline

Process 1: trimReads
- Input: Raw sequencing reads from channel1
- Output: Trimmed reads into channel2
- Tool: Trimmomatic
- Description: Trims low-quality bases, applies sliding window trimming, discards reads <36 bp.

Process 2: alignReads
- Input: Trimmed reads from channel2
- Output: BAM files into channel3
- Tool: BWA + Samtools
- Description: Aligns trimmed reads to reference genome, converts SAM to BAM.

Data Flow Diagram:
channel1 (raw reads) → trimReads → channel2 (trimmed reads) → alignReads → channel3 (BAM files)
```


