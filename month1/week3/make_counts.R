set.seed(42)

genes <- paste0("gene", 1:200)
counts <- matrix(rnbinom(200 * 6, mu = 100, size = 10), nrow = 200)
rownames(counts) <- genes
colnames(counts) <- c("ctrl_1", "ctrl_2", "ctrl_3", "treat_1", "treat_2", "treat_3")

coldata <- data.frame(
  sample = colnames(counts),
  condition = factor(c("control", "control", "control", "treated", "treated", "treated"))
)

out_dir <- "."
write.csv(counts, file.path(out_dir, "counts.csv"))
write.csv(coldata, file.path(out_dir, "coldata.csv"), row.names = FALSE)

cat("Saved counts.csv and coldata.csv\n")