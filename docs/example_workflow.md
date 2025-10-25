**Workflow Documentation**

### Process Names

1. `trimReads`
2. `alignReads`

### Inputs and Outputs

#### `trimReads` Process

* **Input**: `reads` file from `channel1`
* **Output**: `trimmed_*` files into `channel2`

#### `alignReads` Process

* **Input**: `trimmed_reads` files from `channel2`
* **Output**: `.bam` files into `channel3`

### Tools Used

1. `trimmomatic`
2. `bwa`
3. `samtools`

### Step-by-Step Description

#### `trimReads` Process

1. Trims the input reads using `trimmomatic` with the following parameters:
	* `SE`: Single-end trimming
	* `LEADING:3`: Trim leading bases (up to 3)
	* `TRAILING:3`: Trim trailing bases (up to 3)
	* `SLIDINGWINDOW:4:15`: Sliding window trimming with a window size of 4 and a minimum quality score of 15
	* `MINLEN:36`: Minimum read length of 36

#### `alignReads` Process

1. Aligns the trimmed reads using `bwa mem` with the following parameters:
	* `reference.fasta`: Reference genome file
	* `$trimmed_reads`: Input trimmed reads file
2. Converts the alignment output to BAM format using `samtools view -Sb -`
3. Saves the aligned reads in a `.bam` file with the same name as the input trimmed reads file

### Data Flow Diagram

```
          +---------------+
          |  channel1    |
          +---------------+
                  |
                  v
+-------------------+
|   trimReads     |
+-------------------+
                  |
                  v
+---------------+
|  channel2     |
+---------------+
                  |
                  v
+-------------------+
|   alignReads   |
+-------------------+
                  |
                  v
          +---------------+
          |  channel3    |
          +---------------+
```

This workflow documentation provides a clear and structured overview of the two processes: `trimReads` and `alignReads`. The inputs, outputs, tools used, and step-by-step descriptions are all clearly outlined. The simple text-based data flow diagram shows the flow of data between the different channels.

