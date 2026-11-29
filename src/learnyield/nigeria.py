"""Nigeria out-of-school estimates, verified against primary/secondary sources (data/external/SOURCES.md, accessed 2026-11-28).
Never merged into one number: they differ by age range and method."""
ESTIMATES = [
    {"estimate": "20.0 million", "value_m": 20.0, "covers": "Primary + secondary school age (ages 6-18)", "year": "2022 release (reference year not stated)",
     "method": "UIS + GEM Report VIEW model: administrative data combined with household surveys and censuses",
     "source": "GEM Report World Education Blog, 2 Sept 2022", "url": "https://world-education-blog.org/2022/09/02/nigeria-has-more-children-out-of-school-than-any-other-country-why/",
     "primary": True},
    {"estimate": "9.6 million", "value_m": 9.6, "covers": "Primary school age only", "year": "2020",
     "method": "Same VIEW model (primary-age component)", "source": "GEM Report World Education Blog, 2 Sept 2022",
     "url": "https://world-education-blog.org/2022/09/02/nigeria-has-more-children-out-of-school-than-any-other-country-why/", "primary": True},
    {"estimate": "9.07 million", "value_m": 9.07, "covers": "Primary school age only", "year": "2023",
     "method": "UIS enrolment-based indicator (SE.PRM.UNER) via World Bank WDI; not the VIEW model",
     "source": "World Bank WDI", "url": "https://data.worldbank.org/indicator/SE.PRM.UNER?locations=NG", "primary": True},
    {"estimate": "\"just under seven million\"", "value_m": 7.0, "covers": "Not stated", "year": "Stated January 2020",
     "method": "Not stated for this figure. In 2022 a ministry spokesman described the government's general method as population-commission births minus school-census enrolment",
     "source": "New Telegraph, 15 Sept 2022, quoting the Minister of Education (secondary source)",
     "url": "https://newtelegraphng.com/nigerias-20m-out-of-school-children-and-transforming-education-summit-way-forward/", "primary": False},
]
WHY_THEY_DIFFER = [
    "Age range: 20m covers ages 6-18 (primary and secondary); 9.1-9.6m covers primary age only.",
    "Method: the VIEW model blends household surveys and censuses with administrative data; the WDI figure is enrolment-based; "
    "the method behind the government's 2020 figure was not stated (a ministry spokesman later described the government approach as births minus school-census enrolment).",
]
