# Multimodal AI Classification Instructions

## Prompt provenance

The following is a reconstructed summary of the shared classification task, not a verbatim transcript of each original conversation. Exact model versions and complete interaction logs are not documented here.

## Input

Contemporary 2023 RGB aerial imagery of the Virginia Tech campus and surrounding Blacksburg area. No manually labeled training polygons were supplied to the AI systems.

## Reconstructed prompt

> Classify the supplied aerial image into five mutually exclusive land-cover categories: buildings (0), roads and sidewalks (1), grass (2), forestry/tree canopy (3), and water (4).
>
> Preserve the source image's geographic extent, spatial arrangement and geometry. Do not invent, relocate or reconstruct geographic features. Maintain NoData regions. Return a georeferenced integer classification raster if possible, or a lossless categorical mask aligned with the input image.
>
> Use the following display colors for a color-coded output: buildings #800000, roads and sidewalks #FFFFFF, grass #FF6600, forestry #999999, and water #008EAF. Use discrete class colors rather than blended colors.

## Models evaluated

- ChatGPT (OpenAI)
- Gemini (Google)
- Claude (Anthropic)

## Evaluation

Outputs were visually inspected for individual building footprints, road connectivity, vegetation separation, water representation and geographic fidelity. Reported class shares were recorded where available. These shares are not accuracy estimates.

## Future reproducibility requirements

Archive the exact prompts, model versions, input raster metadata, output masks and any generated processing code. Verify pixel alignment and NoData handling before quantitative evaluation or integration with other classifiers.
