library(tidyverse)

source(here::here("R", "utils", "party_logos.R"))

# Party map from the 22 Drugskompas items: per party the mean answer on each axis (eens = +1, neutraal = 0,
# oneens = -1, multiplied by the item's direction so that +1 always means less strict), over the items on
# which the party has a known position. The same calculation places the user on the map in the Drugskompas.
# Input: data/stemhulp/stemhulp_topics.csv and stemhulp_items.csv. Output: output/fig_party_map_stemhulp.pdf/png
# (English) and output/fig_party_map_stemhulp_nl.png (Dutch, no title; embedded in stemhulp/drugskompas.html)

items <- read_csv(here::here("data", "stemhulp", "stemhulp_items.csv"), show_col_types = FALSE)
topics <- read_csv(here::here("data", "stemhulp", "stemhulp_topics.csv"), show_col_types = FALSE)

party_means <- topics |>
  filter(position != "onbekend") |>
  inner_join(items, by = "topic_id") |>
  mutate(score = dir * c(eens = 1, neutraal = 0, oneens = -1)[position]) |>
  summarise(score = mean(score), .by = c(party, axis)) |>
  pivot_wider(names_from = axis, values_from = score) |>
  mutate(n = 1)

n_items <- count(items, axis) |> deframe()
quadrants <- tibble(
  qx = c("left", "right", "left", "right"), qy = c("top", "top", "bottom", "bottom"),
  fill = c("#E69F00", "#009E73", "#56B4E9", "#CC79A7")
)

# labels per language; the Dutch version has no title because the Drugskompas page supplies its own
txt <- list(
  en = list(quad = c("Double standards", "Liberals", "Abstainers", "Reformers"),
            ticks = c("Stricter\noption", "", "In the\nmiddle", "", "Less strict\noption"),
            x = "Illicit drugs", y = "Alcohol and tobacco",
            title = "Parties on the 22 Drugskompas items: illicit drugs vs alcohol and tobacco",
            subtitle = paste0("Mean answer per axis (eens / neutraal / oneens), scored so that +1 is always the less strict option,\n",
                              "over the items with a known position. Illicit drugs: ", n_items[["x"]], " items; alcohol and tobacco: ", n_items[["y"]], " items.\n",
                              "Dashed lines = in the middle (0); dots = exact positions (logos moved apart).")),
  nl = list(quad = c("Dubbele maat", "Liberaal", "Onthouders", "Hervormers"),
            ticks = c("Strengere\noptie", "", "In het\nmidden", "", "Minder strenge\noptie"),
            x = "Illegale drugs", y = "Alcohol en tabak", title = NULL, subtitle = NULL)
)

lim <- c(-1.15, 1.15)
logo_scale <- 0.48
panel_mm <- c(5.45, 3.95) * 25.4
data <- place_logos(party_means, lim, lim, panel_mm, logo_scale, rx = 0.25, ry = 0.25)
moved <- filter(data, abs(x - x0) / diff(lim) * panel_mm[1] > 1 | abs(y - y0) / diff(lim) * panel_mm[2] > 1)

quad <- quadrants |>
  mutate(xmin = if_else(qx == "left", lim[1], 0), xmax = if_else(qx == "left", 0, lim[2]),
         ymin = if_else(qy == "bottom", lim[1], 0), ymax = if_else(qy == "bottom", 0, lim[2]),
         lx = if_else(qx == "left", lim[1] + 0.02, lim[2] - 0.02),
         ly = if_else(qy == "bottom", lim[1] + 0.03, lim[2] - 0.03),
         hjust = if_else(qx == "left", 0, 1), vjust = if_else(qy == "bottom", 0, 1))

party_map <- function(t) ggplot(data, aes(x, y)) +
  geom_rect(data = quad, aes(xmin = xmin, xmax = xmax, ymin = ymin, ymax = ymax), fill = quad$fill,
            alpha = 0.1, inherit.aes = FALSE) +
  geom_text(data = quad, aes(lx, ly, label = t$quad, hjust = hjust, vjust = vjust),
            colour = colorspace::darken(quad$fill, 0.35), fontface = "bold", size = 2.6, inherit.aes = FALSE) +
  geom_hline(yintercept = 0, linetype = "dashed", linewidth = 0.3, colour = "grey50") +
  geom_vline(xintercept = 0, linetype = "dashed", linewidth = 0.3, colour = "grey50") +
  geom_segment(data = moved, aes(x0, y0, xend = x, yend = y), colour = "grey35", linewidth = 0.3) +
  geom_point(aes(x0, y0), size = 0.9, colour = "grey20") +
  annotation_custom(logo_grob_plain(data, lim, lim, logo_scale)) +
  scale_x_continuous(breaks = seq(-1, 1, 0.5), labels = t$ticks) +
  scale_y_continuous(breaks = seq(-1, 1, 0.5), labels = t$ticks) +
  coord_cartesian(xlim = lim, ylim = lim, expand = FALSE) +
  labs(title = t$title, subtitle = t$subtitle, x = t$x, y = t$y) +
  theme_minimal(base_size = 10) +
  theme(panel.grid.minor = element_blank(), text = element_text(size = 8),
        axis.text = element_text(size = 7, lineheight = 0.9), plot.margin = margin(4, 22, 4, 4),
        plot.title = element_text(size = 10, face = "bold"), plot.subtitle = element_text(size = 7.5, colour = "grey30"))

out <- here::here("output")
ggsave(file.path(out, "fig_party_map_stemhulp.pdf"), party_map(txt$en), width = 6.5, height = 5, device = cairo_pdf)
ggsave(file.path(out, "fig_party_map_stemhulp.png"), party_map(txt$en), width = 6.5, height = 5, dpi = 200, bg = "white")
ggsave(file.path(out, "fig_party_map_stemhulp_nl.png"), party_map(txt$nl), width = 6.5, height = 4.6, dpi = 200, bg = "white")  # used by the Drugskompas page
write_csv(select(party_means, party, x, y), file.path(out, "party_map_stemhulp_scores.csv"))
