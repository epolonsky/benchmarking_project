# benchmarking_project

# Project Overview

This project aims to benchmark four orthology prediction tools to investigate their accuracy and computational performance.

The four tools benchmarked are:

| Tool | Version | Execution Method | Source |
|------|---------|------------------|--------|
| SonicParanoid2 | 2.0.9 | Pixi environment (pixi) | [SonicParanoid2 GitLab](https://gitlab.com/salvo981/sonicparanoid2) |
| Proteinortho   | 6.3.6  | Conda environment (proteinortho_env) | [Proteinortho GitLab](https://gitlab.com/paulklemm_PHD/proteinortho/-/tree/master?ref_type=heads)   |
| OrthoFinder    | 2.5.5 | Conda environment (of2_env) | [OrthoFinder GitHub](https://orthofinder.github.io/OrthoFinder/) |
| OrthoLoger     | 3.9.1 | Pixi environment (pixi) | [OrthoLoger WebPage](https://orthologer.ezlab.org/) |


The tools were evaluated using the QfO 2020_04 reference proteome dataset, which contains 78 species. 

## Research Questions

Our project addresses three main questions:

1. **Accuracy:** Which tool most accurately identifies orthologous genes?
2. **Efficiency:** Which tool has the shortest runtime and lowest memory usage?
3. **Agreement:** How much overlap exists between the ortholog predictions made by the four tools, and how many predictions are unique to each tool?

## Background

Orthologs are genes in different species that evolved from a common ancestral gene. Orthologous genes often retain similar biological functions, making them useful for transferring functional annotations between species and studying evolutionary relationships.

Computational tools identify orthologs using different combinations of sequence similarity searches, reciprocal best-hit approaches, graph clustering, and phylogenetic analysis. Because these methods differ, they may produce different orthology predictions and computational requirements.

## Repository Layout 

The root directory `benchmarking_project` contains all the environment files needed to run the tools. This includes the `pixi.lock`, `pixi.toml`, `orthofinder.yaml`, and the `proteinortho.yaml`. 

Also included is the `QFO_README.md` file. This file is copied from the QfO bencmarking-webservice. This contains the general information and proteome ID for each species within the dataset. 

The `proteinortho6.pl` file is copied from the official Proteinortho GitLab, which contains the perl script to run Proteinortho.

There are also 2 test data directories within the root directory. The `orthofinder_test_data` directory contains test data provided by the official OrthoFinder GitHub. The `proteinortho_test_data` contains test data provided by the official Proteiortho GitLab.

The `Analysis_Code` directory contains all the files used to analyze the tools. This includes the `benchmarking_commands.md` file, which contains the code to run each tool. The `make_qfo_files.py` file contains the commands to standardize the output of each tool. The `analysis_commands.md` contains commands to analyze the output of each tool, including statistics such as number of ortholog pairs, overlap, and similarity. The `qfo_benchmarking_commands.md` file contains all the code needed to run the QfO bechmarking-webservice after cloning their repo. 

The `Figures_Code` directory contains all the code files needed to create each figure in the results section of our paper.

# Tool Installation

## Prerequisites

Before running the benchmark, complete the following steps:

- Clone the project repository.
- Install Pixi, for the SonicParanoid2 and OrthoLoger environments.
- Install Conda, for the Proteinortho and OrthoFinder environments.

You do not need to install each tool's dependencies manually. They are defined in the environment files included in the repository:

| Tool | Environment file | Created with |
|------|------------------|--------------|
| SonicParanoid2 | `pixi.toml` (environment `sonicparanoid`) | `pixi install -e sonicparanoid` |
| OrthoLoger | `pixi.toml` (environment `orthologer`) | `pixi install -e orthologer` |
| OrthoFinder | `orthofinder.yaml` | `conda env create -f orthofinder.yaml` |
| Proteinortho | `proteinortho.yaml` | `conda env create -f proteinortho.yaml` |

The Pixi environments are also pinned by `pixi.lock`, which records the exact package versions used in this benchmark. Pixi uses it automatically during `pixi install`, so you get the same versions as used in this project.

Clone the repository and enter the project directory:

``` bash
git clone https://github.com/epolonsky/benchmarking_project
cd benchmarking_project
```

## Pixi

Pixi version 0.81.0 was used to install SonicParanoid2 and OrthoLoger.

Install Pixi using the [official installation instructions](https://pixi.prefix.dev/latest/installation/).

Verify the Pixi installation:

```bash
pixi --version
```

## SonicParanoid2

SonicParanoid2 was installed using pixi.

```bash
pixi install -e sonicparanoid
```

Verify the installation:

```bash
pixi run -e sonicparanoid sonicparanoid --help 
```

We used the --graph-only flag because the mmseqs2 functionality required AVX2 support, while the server only supported AVX1. Therefore, we did not use the mmseqs2 functionality.

Run on test data:

The test data was obtained from SonicParanoid using the `sonicparanoid-get-test-data` command.

```bash
# Retrieve the test data from SonicParanoid
pixi run -e sonicparanoid sonicparanoid-get-test-data -o sonicparanoid_test_data

# Run SonicParanoid on the test data
pixi run -e sonicparanoid sonicparanoid -i ./sonicparanoid_test_data/sonicparanoid_test/test_input -o ./sonicparanoid_test_data/sonicparanoid_test/test_output --project-id my_first_run --graph-only
```

<details>
<summary><b>Expected output</b></summary>

SonicParanoid2 outputs its results into the output directory specified in the run command. The results directory contains three subdirectories.

These include:
- **alignments:** Contains intermediate sequence alignment files generated during the protein comparison step.
- **orthologs_db:** Contains pairwise ortholog tables stored in a database structure. These tables can be reused during subsequent or updated runs.
- **runs**: Contains results organized by individual analysis runs. Each run has its own directory containing run information, pairwise ortholog relationships, and multi-species ortholog groups.

The results directory contains two additional files:

- **last_run_info.txt:** Records details about the most recent SonicParanoid2 run, including the run ID, input and output directories, number of input proteomes, analysis settings, alignment tool and parameters, memory and thread settings, and software environment information.
- **snapshot.tsv:** Records information about each input proteome used in the analysis. The file includes a numerical identifier, species name, number of protein sequences, and total number of amino acids. This information helps identify and track the input proteomes used across analyses.

</details>

Run issue we were having before:
[Forum About Error](https://gitlab.com/salvo981/sonicparanoid2/-/work_items/54)

## OrthoFinder

OrthoFinder was installed through a Conda environment.

```bash
conda env create -f orthofinder.yaml
```

Run on test data:

Test data for OrthoFinder was obtained from the OrthoFinder GitHub page.

```bash
# Activate the Conda environment for OrthoFinder
conda activate of3_env

# Run OrthoFinder on the test data
orthofinder -f orthofinder_test_data/
```

<details>
<summary><b>Expected output</b></summary>

OrthoFinder outputs its results into a directory called `Results_Date`, with the "Date" being the date the analysis was run. This results directory contains 13 subdirectories that organize the output files according to their purpose. 

These include:

- **Comparative_Genomics_Statistics:** Contains statistical summaries of orthogroups, ortholog relationships, gene duplications, and species overlaps.
- **Gene_Duplication_Events:** Contains information about inferred gene duplication events.
- **Gene_Trees:** Contains inferred gene trees for orthogroups.
- **Orthogroup_Sequences:** Contains FASTA files with the protein sequences assigned to each orthogroup.
- **Orthogroups:** Contains files listing the genes assigned to each orthogroup, including gene counts and unassigned genes.
- **Orthologues:** Contains files describing orthologous relationships between genes from different species.
- **Phylogenetic_Hierarchical_Orthogroups:** Contains hierarchical orthogroups (HOGs) inferred at different levels of the species tree.
- **Phylogenetically_Misplaced_Genes:** Contains genes identified as potentially misplaced within their gene trees.
- **Putative_Xenologs:** Contains genes identified as potential xenologs, which may have originated through horizontal gene transfer.
- **Resolved_Gene_Trees:** Contains rooted and resolved gene trees for orthogroups.
- **Single_Copy_Orthologue_Sequences:** Contains FASTA files of sequences belonging to single-copy orthogroups.
- **Species_Tree:** Contains the inferred species phylogenetic tree and related files.
- **WorkingDirectory:** Contains intermediate files generated during the OrthoFinder analysis.

The results directory contains two additional files:

- **Citation.txt:** Provides the citation information for OrthoFinder.
- **Log.txt:** Contains information about the analysis execution, including processing steps and progress messages.

For more detailed descriptions of the individual output files, refer to the [Official OrthoFinder Guide to Results](https://orthofinder.github.io/OrthoFinder/tutorials/guide-to-results/). 

</details>

## OrthoLoger
OrthoLoger was installed using pixi.
 
```bash
pixi install -e orthologer
```

Verify the installation:

```bash
pixi run -e orthologer orthologer -v
```

Run on test data:

The test data for OrthoLoger is obtained through running the `run_test.sh` script within OrthoLoger's installation.

```bash
# Run the OrthoLoger set up script
pixi run -e orthologer bash -c 'export PATH="$CONDA_PREFIX/bin:$PATH"; export ODBAPI_URL_VERSION=v12; cd "$CONDA_PREFIX/ORTHOLOGER-3.9.1/test/tests/prot"; bash setup.sh'

# Run OrthoLoger with the test script
pixi run -e orthologer bash -c 'export PATH="$CONDA_PREFIX/bin:$PATH"; export DBAPI_URL_VERSION=v12; "$CONDA_PREFIX/ORTHOLOGER-3.9.1/test/run_test.sh" prot/main'
```

<details>
<summary><b>Expected output</b></summary>

OrthoLoger writes its test data and analysis results within its working directory. For the installed test environment, the test data are located under:

```bash
$CONDA_PREFIX/ORTHOLOGER-3.9.1/test/tests/prot/
```

The run log is stored in:

```bash
$CONDA_PREFIX/ORTHOLOGER-3.9.1/test/tests/prot/RunLogs/
```

The results directory contains 15 subdirectories.

These include:

- **bin:** Contains executable programs and utility scripts required by OrthoLoger.
- **busco:** Contains files associated with BUSCO, which is used to assess the completeness of genome or protein datasets.
- **Cluster:** Contains files related to the clustering of protein sequences into groups.
- **import:** Contains files associated with importing the input data.
- **JobLog:** Contains logs associated with individual computational jobs.
- **logs:** Contains general log files generated during execution.
- **orthologer_test:** Contains pairwise comparison files, including alignment (.align), best reciprocal hit (.brh), and in-paralog (.inpar) results.
- **PWC:** Contains files associated with pairwise comparisons.
- **Rawdata:** Contains the imported protein data and associated mapping files.
- **refs:** Contains reference files used during the analysis.
- **Results:** Contains the final results generated by the OrthoLoger analysis.
- **RunLogs:** Contains execution logs documenting individual test runs.
- **sbin:** Contains additional executable scripts and utilities.
- **Sequences:** Contains protein sequence files used in the analysis.
- **todo:** Contains files used to organize and track pipeline tasks.

The results directory contains 14 additional files:

- **cleanup.sh:** Shell script used to remove temporary files and clean up the working directory.
- **orthologer_conf.sh:** Configuration file containing settings for the OrthoLoger pipeline.
- **orthologer_conf.sh.bck_pipeline:** Backup configuration file associated with the pipeline.
- **orthologer.sh:** Main shell script used to execute the OrthoLoger pipeline.
- **orthomapper_conf.sh:** Configuration file containing settings for the OrthoMapper pipeline.
- **orthomapper.sh:** Shell script used to execute the OrthoMapper pipeline.
- **prot_main.txt:** Text file containing protein-related information or settings for the main test.
- **prot_short.txt:** Text file containing protein-related information or settings for the shorter test.
- **README:** Provides documentation and instructions related to the OrthoLoger test installation.
- **run_test0_main.sh:** Shell script used to execute the main test.
- **run_test0_short.sh:** Shell script used to execute the shorter test.
- **run_test1_localmap.sh:** Shell script used to execute the local mapping test.
- **setup.log:** Log file documenting the setup process.
- **setup.sh:** Shell script used to configure and prepare the test environment.

</details>

To copy the generated test data into your own project directory:

Run the following commands from the root directory of the cloned benchmarking project:

```bash
# make the OrthoLoger test data directory
mkdir orthologer_test_data

# Copy the OrthoLoger results into the OrthoLoger test data directory
cp -r $CONDA_PREFIX/ORTHOLOGER-3.9.1/test/tests/prot/* orthologer_test_data/
```

From the project root, you can check the location of the OrthoLoger test script with:

```bash
pixi run -e orthologer bash -c 'echo "$CONDA_PREFIX"; find "$CONDA_PREFIX" -type f -name run_test.sh'
```

## Proteinortho
Proteinortho was installed through a Conda environment.

```bash
conda env create -f proteinortho.yaml
```

Run on test data:

Test data for Proteinortho was obtained from the Proteinortho GitLab page.

```bash
# activate the proteinortho Conda environment
conda activate proteinortho_env

# run the perl script on the test data
perl proteinortho6.pl -project=proteinortho_test_data proteinortho_test_data/C.faa proteinortho_test_data/E.faa proteinortho_test_data/L.faa proteinortho_test_data/M.faa
```

The Proteinortho command assumes that proteinortho6.pl is available from the current directory, otherwise it can be downloaded into the directory from the Proteinortho GitLab page.

<details>
<summary><b>Expected output</b></summary>

Proteinortho outputs its results into the directory you run it from. The results contain six files. The -project option identifies the project name used for the run and the prefix names for the output files.

These include:

- **proteinortho_test_data.blast-graph:** Contains the initial reciprocal-best-hit graph generated from the sequence similarity comparisons, before orthology clustering.
- **proteinortho_test_data.info:** Records information about the Proteinortho run, including execution details and analysis settings.
- **proteinortho_test_data.proteinortho-graph:** Contains the orthology graph after clustering and filtering. It represents the predicted pairwise ortholog relationships.
- **proteinortho_test_data.proteinortho-graph.summary:** Provides summary statistics describing the orthology graph and its connected groups.
- **proteinortho_test_data.proteinortho.html:** Provides an HTML representation of the predicted orthologous groups that can be viewed in a web browser.
- **proteinortho_test_data.proteinortho.tsv:** Contains the predicted orthologous groups in tab-separated format, including group statistics and the gene identifiers assigned to each species.

For more detailed descriptions of the individual output files, refer to `Output Files Overview` section in the [Official Proteinortho Gitlab](https://gitlab.com/paulklemm_PHD/proteinortho). 

**Note:** Proteinortho may generate additional output files, such as the `.proteinortho.html` and `.proteinortho-graph.summary` files. However, these files are not generated in every run. Automatic HTML generation is limited to runs with fewer than 10 input proteomes and graph summary generation depends on additional conditions, including graph size (smaller than 50 MB) and the availability of the required summary script. Therefore, these files may be absent when running Proteinortho with larger datasets.

</details>

# Data Selection

The data for this project was selected from the European Bioinformatics Institute (EBI) Quest for Orthologs (QfO) reference proteome collection. The collection of datasets can be found using the link below.

[QfO previous reference proteome releases](https://ftp.ebi.ac.uk/pub/databases/reference_proteomes/previous_releases/)

The dataset we used in this project: 

[QfO release 2020_04](https://ftp.ebi.ac.uk/pub/databases/reference_proteomes/previous_releases/qfo_release-2020_04/)

Reference proteomes provide protein sequences for different species and can be used as input for orthology inference tools. This dataset was chosen because it is compatible with the most tools, allowing for a more seamless process. 

# Comparing the Tools

Runtime and memory usage were measured using /usr/bin/time --verbose, which records elapsed execution time and maximum resident set size (peak memory usage). These measurements were used to compare the computational efficiency of the four orthology prediction tools.

The tools were compared using the following measures:

| Category | Measurement |
|----------|-------------|
| Runtime and Memory | *`/usr/bin/time --verbose`* |
| Agreement | Pairwise overlap, Jaccard similarity, predictions unique to each tool, and predictions shared by all four tools |
| Accuracy |	Precision, Recall, F1-Score |

# Accuracy Benchmarking

The accuracy of the four orthology prediction tools were evaluated using the [QFO benchmark-webservice](https://github.com/qfo/benchmark-webservice). The benchmarking webservice was used to compare the orthology predictions generated by each tool against the QfO 2020_04 reference data and calculate accuracy metrics, including precision, recall, and F1 score. 

Before submitting predictions to the benchmarking pipeline, the output files were standardized and filtered to retain only protein identifiers recognized by the reference mapping file. This preprocessing was necessary for the benchmarking pipeline to successfully process the prediction files.

## Implementation Notes and Limitations

The benchmarking workflow initially failed during input validation because some protein identifiers in the original prediction files were not present in the QfO 2020 reference mapping file (mapping.json.gz). To resolve this issue, the prediction files were filtered to retain only ortholog pairs in which both protein identifiers were present in the reference mapping file. This filtering was performed separately for each tool before submitting the files to the benchmarking workflow. As a result, some predictions were excluded from the accuracy evaluation because their identifiers could not be mapped to the reference data. Therefore, the reported accuracy metrics are based on the filtered prediction sets rather than the complete original prediction sets.

Additionally, the benchmarking workflow was run on a server where the user account did not have permission to access the standard Docker daemon or administrative privileges to configure system-wide Docker access. To overcome this limitation, rootless Docker was used. The DOCKER_HOST environment variable was configured to point to the user-level Docker socket (/run/user/2017/docker.sock), allowing Nextflow to execute the benchmarking workflow using the Docker profile without requiring root privileges.

# Code for project

## Computational Performance 
All the code used to run the four tools is in the `benchmarking_commands.md` file. The  *`/usr/bin/time --verbose`* command was used to run each of the tools. All the code used to standardize tool output for the benchmark-webservice pipeline is in the `make_qfo_files.py` file.

## Ortholog Prediction Counts and Tool Agreement
All the code used to analyze agreement between tools and identify tool specific (unique) predictions and ortholog pairs shared among all four tools is in the `analysis_commands.md` file. 

## Accuracy
All the code used to run the accuracy benchmark is in the `qfo_benchmarking_commands.md` file.

## Figures
Figure 1 was made in Excel using the statistics from the  *`/usr/bin/time --verbose`* command. 

Figure 2 was made using the `upset_plot.py` file. 

Figure 3 was made using the `jaccard_heatmap.py` file.

Figure 4 was made using the `species_comparison_heatmap.py` file.

Figure 5 was made in Excel using the data outputted from the QfO benchmark-webservice pipeline.

