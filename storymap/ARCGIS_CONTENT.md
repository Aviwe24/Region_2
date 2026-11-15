# Inclusionary Housing story map: content for ArcGIS StoryMaps

This guide rebuilds the Inclusionary Housing (ISDP) story in the ArcGIS StoryMaps
builder, following the structure of the example story, *City of Yes for Housing
Opportunity* (NYC Department of City Planning, https://arcg.is/09L5OD).

Each section below names the StoryMaps block to add, then gives the text to paste.
The web version of the same story is `storymap/index.html` (rebuild it with
`python3 storymap/build.py`).

## How the example is built

The example is a single long story with no chapters. In order, it uses:

1. A full cover with a photo, and the title panel at the bottom centre with a gradient.
2. A navigation bar with three links.
3. Large paragraphs and paragraphs of introduction.
4. A photo, then an H3 statement and a large paragraph.
5. A docked sidecar with two slides of charts on the context.
6. A quote and a paragraph.
7. "Elements of the Proposal": for each of six elements, a title-card image,
   one or two large paragraphs, then a docked or floating sidecar of
   before-and-after renderings. One element also has a swipe block.
8. "Questions?" with a contact line, then a single-sided timeline.
9. "Check out additional resources" with two buttons, then credits.

The theme is Summit. Narrative panels use the themed panel style, and slides
use fade transitions.

## Theme and colours

Use the Summit theme, or a custom theme with these colours from the City of
Johannesburg house style:

| Role | Colour |
| --- | --- |
| Accent, headings, buttons | Evening Green `#005470` |
| Cover and statement grounds | Black `#000000` with white text |
| Title cards and highlights | Golden Yellow `#FFB600`, with Charcoal `#686058` or Ink `#0D0D0D` text |
| Body text | Ink `#0D0D0D` |
| Page ground | White `#FFFFFF`; panels on Stone `#E8E7E6` |

Font: Arial (or Arimo). Keep corners square.

## Map layers and symbology

Make the web maps from the two layers in this repository.

**Regions** (`Regions.json`): unique values on `REGION_ID`, labels `REGION_ID`.
For the GDP map, symbolise `perofGDP` in five classes:

| Class | Regions | Colour |
| --- | --- | --- |
| 5,0% | G | `#9CBCC7` |
| 11,4-12,0% | B, C, D | `#75A3B2` |
| 13,2% | A | `#4F899C` |
| 20,3% | E | `#296F87` |
| 26,3% | F | `#005470` |

Use white labels on the two darkest classes and ink labels on the others.

**Nodal Review** (`NodalReview.json`): unique values on `Zone_Name`:

| Zone | Colour |
| --- | --- |
| Inner City Node | `#005470` |
| Metropolitan Node | `#296F87` |
| Regional Node | `#4F899C` |
| General Urban Zone | `#75A3B2` |
| Sub-Urban Zone | `#9CBCC7` |
| Peri-Urban Zone | `#BBB8B4` |
| LED Zone | `#F09F54` |
| Beyond Urban Development Boundary | `#9BAE88` |

For the map-tour slides, save one map view per slide. Keep the highlighted zones
in their colours and set every other zone to Stone `#E8E7E6`. Draw the region
outlines on top in black, with no fill.

## The story, block by block

### 1. Cover
Block: Cover, *Full*, title panel bottom centre, gradient.
Media: a photo of a mixed-income development or street, or the Nodal Review map
on a black ground with the nodes in Golden Yellow.

- Title: **Inclusionary Housing**
- Summary: Affordable homes in the well-located parts of Johannesburg, built as part of new private developments.
- Byline: Story map for the ISDP.

### 2. Navigation
Block: Navigation. Link to the headings *Elements of the policy*, *Where it
applies*, *Region by region* and *Timeline*.

### 3. Introduction
Block: Text, large paragraph.
> Most of Johannesburg's jobs, public transport and services sit in a few well-located parts of the city. Many households on low incomes live far from them, in a pattern set by apartheid planning.

Block: Text, paragraphs.
> Long and costly commutes take a large share of household income and time. The Spatial Development Framework 2040 sets out a more compact city, with more people living close to jobs and public transport. It calls for inclusionary housing as one way to get there.
>
> The City's Inclusionary Housing Policy, approved by Council in February 2019, asks developers who build 20 or more homes to make part of each development affordable to lower-income households. In return, they can build more on the same land and provide less parking.
>
> This story map shows what the policy asks for, where the Nodal Review supports the higher densities that make it work, and how the City's seven regions compare.

Block: Text, H3, then a large paragraph.
> **A more inclusive city is possible.**
> Every new development in a well-located area is a chance to house people across a range of incomes.

### 4. Context sidecar
Block: Sidecar, *Docked*, narrative panel at the start, medium.

| Slide | Media | Panel text |
| --- | --- | --- |
| 1 | Regions map, labels A-G | **Johannesburg covers 1 645 km² across seven regions.** The regions range in size from 149,14 km² in Region B to 321,63 km² in Region G, the largest. |
| 2 | Regions by GDP share | **Economic activity is concentrated in two regions.** Region F, which includes the Inner City, produces 26,3% of the City's GDP. Region E, which includes Sandton, produces 20,3%. Together they produce close to half of the City's output on a quarter of its land. Region G, the largest region, produces 5,0%. |
| 3 | Nodal Review, all zones | **The Nodal Review sets out where the City wants growth.** It divides the city into zones, from high-intensity nodes to land beyond the urban development boundary. The zones guide the density and mix of uses the City supports on each site. |

### 5. Quote
Block: Quote.
> Inclusionary housing ties new affordable homes to the places where the city is growing.

Block: Text, paragraph.
> The policy links affordable homes to private development. It uses development rights, rather than housing subsidies, as the incentive.

### 6. Elements of the policy
Block: Separator, then Text H3 **Elements of the policy**.

For each element, add a title-card image (Golden Yellow block, title in
Charcoal), the text, then the sidecar.

**Element 1: Which developments it applies to**
> *(large paragraph)* The policy applies to new residential developments of 20 or more dwelling units.
>
> The 2018 draft proposed a threshold of 10 units. The policy approved in 2019 set it at 20.

**Element 2: How much is inclusionary**
> *(large paragraph)* Developers choose how to provide the inclusionary units: as a share of the homes, or as a share of the floor area.

Sidecar, *Docked*, start, small. Media: three diagrams (a grid of 100 homes;
the same grid with 30 homes marked; a floor-area bar split 80/20). Export them
from the web version, or redraw them.

| Slide | Panel text |
| --- | --- |
| 1 | Take a new development of 100 homes. |
| 2 | At least 30 of them, 30% of the units, are inclusionary units. They are rented at a capped rent, set at R2 100 a month in 2018 prices, or sold to low- and middle-income households. |
| 3 | Or the developer sets aside 20% of the residential floor area as smaller units. These units are about half the average size of the other units in the development, between 18 m² and 150 m². |

**Element 3: What developers get in return**
> *(large paragraph)* The policy offsets the lower income from inclusionary units with extra development rights.

Sidecar, *Docked*, narrative panel at the end, large, in the style of the
example's parking slides (H3 plus a large paragraph):

| Slide | H3 | Large paragraph |
| --- | --- | --- |
| 1 | More floor area | A higher floor area ratio (FAR) to fit the inclusionary units on the site. |
| 2 | Higher density | More dwelling units per hectare than the site's rights would otherwise allow. |
| 3 | Less parking | Inclusionary units carry half the usual parking requirement. Parking is costly to build, and many households in inclusionary units will rely on public transport. |

### 7. Where it applies
Block: Text H3 **Where it applies**, then a large paragraph.
> The Nodal Review sets how much development each part of the city can take. That decides where inclusionary units fit most easily.

Sidecar, *Floating panel* (map tour), start:

| Slide | Map view | Panel text |
| --- | --- | --- |
| 1 | Inner City, Metropolitan and Regional Nodes | **181 km²** Nodes cover about 11% of the city's land. The Inner City Node (20,27 km²), the Metropolitan Nodes (113,08 km²) and the Regional Nodes (47,75 km²) are where the City supports the highest densities and the widest mix of uses, close to jobs and public transport. |
| 2 | General Urban Zone | **274,29 km²** The General Urban Zone covers the established urban areas around the nodes. It covers 41,0% of Region B and 36,7% of Region D. |
| 3 | Sub-Urban Zone | **589,05 km²** The Sub-Urban Zone is the largest zone, at 34,6% of the area mapped. It covers most of the city's lower-density suburbs, and more than half of Region C (52,7%). |
| 4 | Peri-Urban, LED and Beyond the boundary | At the edges, the City limits urban development. The Peri-Urban Zone (212,16 km²) and the land beyond the urban development boundary (319,53 km²) lie at the city's edge. The LED Zone (128,16 km²) covers industrial and economic land. |

Block: Swipe. Left: Regions by GDP share. Right: Nodal Review zones.
Title: **Compare the regions with the zones**.

### 8. Region by region
Block: Text H3 **Region by region**, then a large paragraph.
> Nearly 30% of Region F lies in a node. In Region G, the largest region, it is 1%.

Block: Chart (bar), *Share of each region's land in a node (%)*:

| Region | Land in a node |
| --- | --- |
| F | 29,6% |
| B | 15,8% |
| E | 10,5% |
| A | 10,1% |
| D | 9,5% |
| C | 7,3% |
| G | 1,0% |

Block: Text, paragraph.
> Region G produces 5,0% of the City's GDP. Only 1,0% of its land is in a node, and 46,5% lies beyond the urban development boundary. Region F, with the Inner City, has the most land where the City supports high densities.

Block: Table (or an image of the heatmap from the web version), *Share of
each region's land in each Nodal Review zone (%)*:

| Region | Inner City | Metro | Regional | General Urban | Sub-Urban | Peri-Urban | LED | Beyond boundary | GDP share |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A | 0,0 | 7,1 | 3,0 | 3,3 | 39,1 | 12,8 | 6,3 | 28,4 | 13,2 |
| B | 0,0 | 13,3 | 2,5 | 41,0 | 38,6 | 3,1 | 1,5 | 0,0 | 12,0 |
| C | 0,0 | 3,3 | 4,0 | 11,6 | 52,7 | 11,4 | 12,0 | 5,0 | 11,9 |
| D | 0,0 | 7,7 | 1,8 | 36,7 | 13,1 | 15,0 | 13,8 | 11,8 | 11,4 |
| E | 0,0 | 5,7 | 4,8 | 28,3 | 45,1 | 13,8 | 2,3 | 0,0 | 20,3 |
| F | 9,2 | 16,2 | 4,2 | 15,1 | 29,8 | 4,5 | 0,4 | 20,8 | 26,3 |
| G | 0,0 | 0,3 | 0,7 | 3,5 | 24,8 | 11,2 | 13,0 | 46,5 | 5,0 |

Calculated by overlaying the Regions and Nodal Review layers on a 40 m grid
(`storymap/build.py`). Region areas from the overlay are within 0,5% of the
`Area` field. To check in ArcGIS Pro, run *Tabulate Intersection* with Regions
as the zone features and Nodal Review as the class features.

### 9. Timeline
Block: Timeline, single side.

| Date | Text |
| --- | --- |
| 2016 | Council adopts the Spatial Development Framework 2040, which calls for inclusionary housing. |
| 2018 | The City publishes the draft Inclusionary Housing Policy for public comment. It proposes that 20% of the units in developments of 10 or more units be inclusionary. |
| February 2019 | Council approves the Inclusionary Housing Incentives, Regulations and Mechanisms. |
| February 2020 | Council approves the Nodal Review. |
| ISDP | *To add: the ISDP's stage, dates and how it carries inclusionary housing forward.* |

### 10. Resources and credits
Block: Text H3 **Read more**, then buttons:

- City media statement, February 2019: https://joburg.org.za/media_/Pages/Media/Media%20Statements/2019%20Media%20Statements/2019%20February%20Media%20Statements/Joburg-takes-a-step-forward-in-addressing-unequal-spatial-development.aspx
- C40 case study: https://www.c40.org/case-studies/johannesburg-inclusionary-housing/
- Policy summary, 2019: https://www.cliffedekkerhofmeyr.com/en/news/publications/2019/Real/real-estate-alert-18-march-the-city-of-johannesburg-inclusionary-housing-policy-2019.html

Block: Credits. Name the department and the year, and list the data layers.

## Check before publishing

The policy figures come from public summaries, and they do not all agree.
Confirm each one against the adopted policy document:

- [ ] Threshold: 20 or more dwelling units (the 2018 draft said 10).
- [ ] Inclusionary share: 30% of units (some summaries give 20%, the draft figure).
- [ ] Rent cap: R2 100 a month in 2018 prices, and how it escalates.
- [ ] Floor-area option: 20% of residential floor area, units about half the average size, 18-150 m².
- [ ] Ownership option and the income band of eligible households.
- [ ] Incentives: FAR increase, density increase, half parking for inclusionary units. Do they vary by Nodal Review zone?
- [ ] Dates: Council approval (February 2019), the date the policy took effect, and the Nodal Review approval (February 2020).
- [ ] The ISDP timeline entry.
- [ ] Region place names: Region E includes Sandton; Region F includes the Inner City.

All area, GDP-share and overlay figures come from the two layers in this
repository.
