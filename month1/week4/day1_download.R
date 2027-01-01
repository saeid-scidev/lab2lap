#!/usr/bin/env Rscript
# Day 1 — Download / verify GSE238252 count matrices
# Data source: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE238252

args <- commandArgs(trailingOnly = FALSE)
file_arg <- grep("^--file=", args, value = TRUE)
script_dir <- if (length(file_arg) > 0) {
  dirname(normalizePath(sub("^--file=", "", file_arg)))
} else {
  getwd()
}

data_dir <- file.path(script_dir, "data")
dir.create(data_dir, recursive = TRUE, showWarnings = FALSE)

files <- c(
  "GSE238252_I79old.count.txt.gz",
  "GSE238252_I79young.count.txt.gz"
)

base_url <- "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE238nnn/GSE238252/suppl/"

for (f in files) {
  dest <- file.path(data_dir, f)
  if (!file.exists(dest)) {
    message("Downloading: ", f)
    download.file(paste0(base_url, f), dest, mode = "wb")
  } else {
    message("Already present: ", f)
  }
  cat(f, "→", file.info(dest)$size, "bytes\n")
}