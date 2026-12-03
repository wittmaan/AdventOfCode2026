sample_ids <- c(57L, 57L, 55L, 57L, 76L, 78L, 57L, 45L, 43L, 78L, 43L, 76L, 43L, 78L, 57L, 45L, 57L, 76L, 43L, 43L, 76L)

rank_ids <- function(ids, decreasing) {
  frequencies <- table(factor(ids, levels = unique(ids)))
  ranking <- order(if (decreasing) -frequencies else frequencies, seq_along(frequencies), method = "radix")

  frequencies[ranking]
}

product_of_extreme_ids <- function(ids, decreasing) {
  prod(as.integer(head(names(rank_ids(ids, decreasing)), 3L)))
}

read_ids <- function() {
  paths <- commandArgs(trailingOnly = TRUE)

  if (length(paths) == 0L) {
    return(scan(stdin(), what = integer(), quiet = TRUE))
  }

  unlist(lapply(paths, scan, what = integer(), quiet = TRUE), use.names = FALSE)
}

main <- function() {
  stopifnot(
    identical(head(names(rank_ids(sample_ids, decreasing = TRUE)), 3L), c("57", "43", "76")),
    product_of_extreme_ids(sample_ids, decreasing = TRUE) == 186276,
    identical(head(names(rank_ids(sample_ids, decreasing = FALSE)), 3L), c("55", "45", "78")),
    product_of_extreme_ids(sample_ids, decreasing = FALSE) == 193050
  )

  tie_ids <- c(5L, 2L, 5L, 2L, 9L)
  stopifnot(
    identical(head(names(rank_ids(tie_ids, decreasing = TRUE)), 1L), "5"),
    identical(head(names(rank_ids(tie_ids, decreasing = FALSE)), 3L), c("9", "5", "2"))
  )

  ids <- read_ids()

  # --- Part one ---
  cat("solution part1: ", product_of_extreme_ids(ids, decreasing = TRUE), "\n", sep = "")

  # --- Part two ---
  cat("solution part2: ", product_of_extreme_ids(ids, decreasing = FALSE), "\n", sep = "")
}

if (sys.nframe() == 0L) {
  main()
}
