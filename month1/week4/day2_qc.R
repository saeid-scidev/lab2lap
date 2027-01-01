read_rsem <- function(path) {
  df <- read.delim(path, row.names = 1, check.names = FALSE)
  # keep only NumReads column; column name may vary slightly
  nr_col <- grep("NumReads", colnames(df), value = TRUE)[1]
  if (is.na(nr_col)) stop("No NumReads column in: ", path)
  mat <- df[, nr_col, drop = FALSE]
  colnames(mat) <- basename(path)  # sample name
  mat
}

old <- read_rsem("data/GSE238252_I79old.count.txt.gz")
young <- read_rsem("data/GSE238252_I79young.count.txt.gz")

cat("old dim:", dim(old), "\n")     # expect 205259 x 1
cat("young dim:", dim(young), "\n") # expect 205259 x 1
print(head(old))

common <- intersect(rownames(old), rownames(young))
counts <- cbind(old[common, ], young[common, ])
cat("Combined dim:", dim(counts), "\n")

counts <- cbind(old, young)
colnames(counts) <- c("I79old", "I79young")
cat("Combined dim:", dim(counts), "\n")  # 205259 x 2

coldata <- data.frame(
  sample = colnames(counts),
  condition = factor(c("old", "young"), levels = c("young", "old"))
)
rownames(coldata) <- coldata$sample
print(coldata)

lib_sizes <- colSums(counts)
print(lib_sizes)

library(DESeq2)
library(ggplot2)
library(pheatmap)

# after reading counts and coldata as above
keep <- rowSums(counts >= 10) >= 1  # with 2 samples, >=1
counts_filt <- counts[keep, ]
cat("After filtering:", dim(counts_filt), "\n")

dds <- DESeqDataSetFromMatrix(
  countData = round(counts_filt),
  colData = coldata,
  design = ~ condition
)

vsd <- vst(dds, blind = TRUE)
pca <- plotPCA(vsd, intgroup = "condition", returnData = TRUE)
p <- ggplot(pca, aes(PC1, PC2, color = condition, label = name)) +
  geom_point(size = 3) + geom_text(vjust = -0.8, size = 3) + theme_bw()
ggsave("pca.png", p, width = 6, height = 5, dpi = 300)

sampleDists <- dist(t(assay(vsd)))
pheatmap(as.matrix(sampleDists), filename = "sample_distances.png")