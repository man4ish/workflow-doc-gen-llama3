process trimReads {
    input:
    file reads from channel1
    output:
    file "trimmed_*" into channel2
    script:
    """
    trimmomatic SE $reads trimmed_$reads LEADING:3 TRAILING:3 SLIDINGWINDOW:4:15 MINLEN:36
    """
}

process alignReads {
    input:
    file trimmed_reads from channel2
    output:
    file "*.bam" into channel3
    script:
    """
    bwa mem reference.fasta $trimmed_reads | samtools view -Sb - > ${trimmed_reads}.bam
    """
}
