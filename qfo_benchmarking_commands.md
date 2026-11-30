# QfO Benchmarking Webservice Commands

This file documents the commands used to set up and run the QfO Benchmarking Webservice to evaluate the accuracy of the four orthology prediction tools.
The QfO Benchmarking Webservice uses a Nextflow workflow to compare orthology predictions against reference data and calculate accuracy metrics.

## Environment Setup

```bash
# Create the Conda environment
conda create -n qfo_bench -c conda-forge -c bioconda nextflow python=3.10 -y

# Activate the environment
conda activate qfo_bench

# Verify Nextflow
nextflow -version
```

## Download and Configure the Benchmarking Webservice

Clone the QfO benchmarking webservice repository and enter its directory:

```bash
git clone https://github.com/qfo/benchmark-webservice
cd benchmark-webservice
```

## Install the required Python dependencies.

```bash
pip install -r requirements.txt
```

## Download the QfO 2020 reference data.

```bash
./fetch_reference_data.py 2020
```

The reference data are downloaded into the reference_data/2020/ directory.

## Java Configuration

Java 17 was used to run the benchmarking workflow. The JAVA_HOME environment variable and system PATH were configured to use the Java 17 installation. This was done because after configuring the conda environment Java 17 was unable to be successfuly installed 

```bash
export JAVA_HOME="$HOME/java17"
export PATH="$JAVA_HOME/bin:$PATH"
hash -r
```

## Rootless Docker Configuration

Docker was used to execute the Nextflow workflow. The class server did not provide the permission to use the Docker daemon root. Therefore, a rootless Docker was configured to allow Docker to run without root privileges.

```bash
# Install the rootless Docker configuration
dockerd-rootless-setuptool.sh install

# Configure the Docker host to use the user-level Docker socket
export DOCKER_HOST=unix:///run/user/2017/docker.sock
```

## Running the Accuracy Benchmark

The benchmarking workflow was run separately for each orthology prediction tool. Nextflow version 22.10.8 was specified using NXF_VER because the benchmarking workflow required compatibility with an older Nextflow version. All input files were standardized and sorted using make_qfo_files.py. These files were further filtered because the original prediction files contained protein identifiers that were not present in the QfO 2020 reference mapping file (mapping.json.gz). These identifiers caused the benchmarking workflow's input validation step to fail. Therefore, the prediction files were filtered to retain only ortholog pairs in which both identifiers were present in the reference mapping file. 

The following commands were run from the benchmark-webservice directory:

```bash
# OrthoFinder
nohup env NXF_VER=22.10.8 nextflow run main.nf -profile docker --input "$HOME/benchmarking_project/QfO_2020_04_benchmarking_service_files/orthofinder_QfO_2020_04_filtered.tsv" --participant_id "orthofinder_run"  --event_year 2020 --goldstandard_dir reference_data/2020 --assess_dir reference_data/data --outdir results_2020_orthofinder &
# OrthoLoger
nohup env NXF_VER=22.10.8 nextflow run main.nf -profile docker --input "$HOME/benchmarking_project/QfO_2020_04_benchmarking_service_files/orthologer_QfO_2020_04_filtered.tsv" --participant_id "orthologer_run"  --event_year 2020 --goldstandard_dir reference_data/2020 --assess_dir reference_data/data --outdir results_2020_orthologer &

# Proteinortho
nohup env NXF_VER=22.10.8 nextflow run main.nf -profile docker --input "$HOME/benchmarking_project/QfO_2020_04_benchmarking_service_files/proteinortho_QfO_2020_04_filtered.tsv" --participant_id "proteinortho_run"  --event_year 2020 --goldstandard_dir reference_data/2020 --assess_dir reference_data/data --outdir results_2020_proteinortho &

# SonicParanoid2
nohup env NXF_VER=22.10.8 nextflow run main.nf -profile docker --input "$HOME/benchmarking_project/QfO_2020_04_benchmarking_service_files/sonicparanoid_QfO_2020_04_filtered.tsv" --participant_id "sonicparanoid_run"  --event_year 2020 --goldstandard_dir reference_data/2020 --assess_dir reference_data/data --outdir results_2020_sonicparanoid &
```









