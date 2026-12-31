# Day 4 — R basics
x <- c(10, 20, 30, 40, 50)
print(mean(x))
print(sd(x))

# data frame
df <- data.frame(
  gene = c("SIRT1", "FOXO3", "TP53"),
  length = c(4107, 3200, 2512)
)
print(df)
print(summary(df))

# Bioconductor check
library(BiocManager)
print(BiocManager::version())