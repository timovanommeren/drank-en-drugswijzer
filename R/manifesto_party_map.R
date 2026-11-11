library(tidyverse)

source(here::here("R", "utils", "party_logos.R"))

# Party map from party statements instead of the voters: every party coded on the 1-9 scale (1 = ban ...
# 9 = free sale) per substance, taking for each cell the highest-ranked source with an explicit position:
# 2025 manifesto > 2023 manifesto > StemWijzer 2025 > Tweede Kamer votes (2023-2026). Codes, sources and
# quotes: data/manifestos/manifesto_codes.csv. Rules:
# - a substance is used only if at least 2/3 of the parties take a position on it; a party without one
#   gets that substance's mean (silence = not pulling the debate either way)
# - a party without a position on every axis is dropped
# - "harddrugs" groups psychedelics, cocaine, speed and heroin (List I without MDMA), coded from statements on
#   hard drugs in general; the separate substances have too few positions and are left out by the 2/3 rule
# x and y are the means over the substances used; dashed lines are the party means (or the status quo,
# with ref_type <- "status_quo" before sourcing). Output: output/fig_party_map_manifestos.pdf

dir <- here::here("data", "manifestos")
codes <- read_csv(file.path(dir, "manifesto_codes.csv"), show_col_types = FALSE)
status_quo <- read_csv(file.path(dir, "manifesto_status_quo.csv"), show_col_types = FALSE)
parties <- unique(codes$party)

coverage <- codes |>
  count(substance) |>
  left_join(select(status_quo, substance, axis), by = "substance") |>
  mutate(used = n >= 2 / 3 * length(parties))
used <- filter(coverage, used)

scores <- expand_grid(party = parties, substance = used$substance) |>
  left_join(select(codes, party, substance, score), by = c("party", "substance")) |>
  left_join(select(used, substance, axis), by = "substance") |>
  mutate(imputed = is.na(score), score = coalesce(score, mean(score, na.rm = TRUE)), .by = substance)

# parties with a stated position on each axis
keep <- scores |>
  summarise(stated = any(!imputed), .by = c(party, axis)) |>
  summarise(keep = all(stated), .by = party)
dropped <- filter(keep, !keep)$party

party_means <- scores |>
  filter(party %in% filter(keep, keep)$party) |>
  summarise(score = mean(score), .by = c(party, axis)) |>
  pivot_wider(names_from = axis, values_from = score) |>
  mutate(n = 1)
sq <- status_quo |> filter(substance %in% used$substance) |> summarise(score = mean(score), .by = axis) |> deframe()
ref_type <- if (exists("ref_type")) ref_type else "mean"
ref <- if (ref_type == "mean") c(x = mean(party_means$x), y = mean(party_means$y)) else sq

substance_label <- c(alcohol = "alcohol", tabak_en_vapes = "tobacco/vapes", cannabis = "cannabis",
                     mdma = "MDMA", harddrugs = "other hard drugs", psychedelica = "psychedelics", cocaine = "cocaine", speed = "speed", heroine = "heroin")
axis_text <- \(a) {
  x <- substance_label[intersect(names(substance_label), filter(used, axis == a)$substance)]
  paste(c(paste(head(x, -1), collapse = ", "), tail(x, 1)), collapse = " and ")
}

option_ticks <- c("Ban (1)", "Research only (2)", "Treatment only (3)", "Prescription only (4)",
                  "Specialist shop,\nnon-profit (5)", "Specialist shop,\nfor-profit (6)",
                  "Sold everywhere,\nno advertising (7)", "Sold everywhere,\nwith advertising (8)", "Free sale (9)")

quadrants <- tibble(
  qx = c("left", "right", "left", "right"), qy = c("top", "top", "bottom", "bottom"),
  label = c("Double standards (status quo)", "Liberals", "Abstainers", "Reformers"),
  fill = c("#E69F00", "#009E73", "#56B4E9", "#CC79A7")
)

# fixed axes: 1.5-5.5 on the illicit drugs, the full 1-9 on alcohol and tobacco
xlim <- c(1.5, 5.5)
ylim <- c(1, 9)
logo_scale <- 0.48
panel_mm <- c(5.45, 3.95) * 25.4
data <- place_logos(party_means, xlim, ylim, panel_mm, logo_scale)
moved <- filter(data, abs(x - x0) / diff(xlim) * panel_mm[1] > 1 | abs(y - y0) / diff(ylim) * panel_mm[2] > 1)

quad <- quadrants |>
  mutate(xmin = if_else(qx == "left", xlim[1], ref[["x"]]), xmax = if_else(qx == "left", ref[["x"]], xlim[2]),
         ymin = if_else(qy == "bottom", ylim[1], ref[["y"]]), ymax = if_else(qy == "bottom", ref[["y"]], ylim[2]),
         lx = if_else(qx == "left", xlim[1] + 0.01 * diff(xlim), xlim[2] - 0.01 * diff(xlim)),
         ly = if_else(qy == "bottom", ylim[1] + 0.015 * diff(ylim), ylim[2] - 0.015 * diff(ylim)),
         hjust = if_else(qx == "left", 0, 1), vjust = if_else(qy == "bottom", 0, 1))

p_map <- ggplot(data, aes(x, y)) +
  geom_rect(data = quad, aes(xmin = xmin, xmax = xmax, ymin = ymin, ymax = ymax), fill = quad$fill,
            alpha = 0.1, inherit.aes = FALSE) +
  geom_text(data = quad, aes(lx, ly, label = label, hjust = hjust, vjust = vjust),
            colour = colorspace::darken(quad$fill, 0.35), fontface = "bold", size = 2.6, inherit.aes = FALSE) +
  geom_hline(yintercept = ref[["y"]], linetype = "dashed", linewidth = 0.3, colour = "grey50") +
  geom_vline(xintercept = ref[["x"]], linetype = "dashed", linewidth = 0.3, colour = "grey50") +
  geom_segment(data = moved, aes(x0, y0, xend = x, yend = y), colour = "grey35", linewidth = 0.3) +
  geom_point(aes(x0, y0), size = 0.9, colour = "grey20") +
  annotation_custom(logo_grob_plain(data, xlim, ylim, logo_scale)) +
  scale_x_continuous(breaks = 1:9, labels = option_ticks, limits = xlim, oob = scales::oob_keep) +
  scale_y_continuous(breaks = 1:9, labels = option_ticks, limits = ylim, oob = scales::oob_keep) +
  coord_cartesian(xlim = xlim, ylim = ylim, expand = FALSE) +
  labs(title = "Parties by stated position: illicit drugs vs alcohol and tobacco",
       subtitle = paste0("Coded 1 (ban) to 9 (free sale) from manifestos 2025/2023, StemWijzer 2025 and Kamer votes.\n",
                         "Only substances on which at least 2/3 of parties take a position; a silent party gets the mean. ",
                         if (length(dropped)) paste0("Dropped (no position on an axis): ", paste(dropped, collapse = ", "), ". ") else "",
                         "\nDashed lines = ", if (ref_type == "mean") paste0("mean of the ", nrow(party_means), " parties") else "status quo",
                         "; dots = exact positions (logos moved apart)."),
       x = paste("Mean position:", axis_text("x")), y = paste0("Mean position:\n", axis_text("y"))) +
  theme_minimal(base_size = 10) +
  theme(panel.grid.minor = element_blank(), text = element_text(size = 8),
        axis.text = element_text(size = 7, lineheight = 0.9), plot.margin = margin(4, 8, 4, 4),
        plot.title = element_text(size = 10, face = "bold"), plot.subtitle = element_text(size = 7.5, colour = "grey30"))

out <- here::here("output")
dir.create(out, showWarnings = FALSE, recursive = TRUE)
suffix <- if (ref_type == "mean") "" else "_status_quo"
ggsave(file.path(out, paste0("fig_party_map_manifestos", suffix, ".pdf")), p_map, width = 6.5, height = 5, device = cairo_pdf)
ggsave(file.path(out, paste0("fig_party_map_manifestos", suffix, ".png")), p_map, width = 6.5, height = 5, dpi = 200, bg = "white")
write_csv(select(party_means, party, x, y), file.path(out, "party_map_manifestos_scores.csv"))
write_csv(scores, file.path(out, "party_map_manifestos_cells.csv"))
