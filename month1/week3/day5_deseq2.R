library(DESeq2)

counts <- read.csv("counts.csv", row.names = 1, check.names = FALSE)
coldata <- read.csv("coldata.csv", row.names = 1)

cat("Count matrix dimensions:", dim(counts), "\n")
print(head(counts[, 1:3]))

dds <- DESeqDataSetFromMatrix(
  countData = counts,
  colData = coldata,
  design = ~ condition
)

dds <- DESeq(dds)
res <- results(dds)

cat("\nDESeq2 results summary:\n")
print(summary(res))

res_ordered <- res[order(res$padj), ]
cat("\nTop 10 genes:\n")
print(head(as.data.frame(res_ordered), 10))

write.csv(as.data.frame(res_ordered), "deseq2_results.csv")
cat("\nSaved deseq2_results.csv\n")