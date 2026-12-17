---
layout: default
title: Getting Started
nav_order: 1
---

# Getting Started with ComStock
{: .fw-500 }

![](/assets/images/city-skyline-istock-1155981768.jpg)

The commercial building sector stock model, or ComStock™, is a highly granular, bottom-up model that uses multiple data sources, statistical sampling methods, and advanced building energy simulations to estimate the annual subhourly energy consumption of the commercial building stock across the United States.

ComStock asks and answers two questions: **(1) How is energy used in the U.S. building stock?** and **(2) What are the impacts of energy saving technologies?** 

{:refdef: style="text-align: center;"}
[Join Our Mailing List](https://www.nlr.gov/buildings/end-use-load-profiles#contact){: .btn .btn-blue .white-text}
{:refdef}

## Quick Links
[Access the Dataset]({{site.baseurl}}{% link docs/data.md %}){: .btn .btn-uo .white-text} &mdash; Visit the [Data page]({{site.baseurl}}{% link docs/data.md %}) for access to the published datasets and details about the various ways to access them.

[Reference Documentation]({{site.baseurl}}{% link docs/resources/resources.md %}#references){: .btn .btn-uo .white-text} &mdash; Refer to the [Reference Documentation]({{site.baseurl}}{% link docs/resources/resources.md %}#references) for details about the methodology and assumptions behind ComStock.

[Upgrade Measures]({{site.baseurl}}{% link docs/upgrade_measures/upgrade_measures.md %}){: .btn .btn-uo .white-text} &mdash; For details about upgrade measures and packages, including modeling methodology, assumptions, relevant ComStock baseline features, and observations from results, visit the [Upgrade Measures page]({{  site.baseurl  }}{% link docs/upgrade_measures/upgrade_measures.md %}).

[Known Issues]({{ site.baseurl }}{% link docs/known_issues.md %}){: .btn .btn-uo .white-text} &mdash; For a summary of known issues in published ComStock datasets, including the affected releases, severity, and status of each, visit the [Known Issues page]({{ site.baseurl }}{% link docs/known_issues.md %}).

[Resources]({{site.baseurl}}{% link docs/resources/resources.md %}){: .btn .btn-uo .white-text} &mdash; Tutorials and How-to guides designed to assist using the data for common use cases, as well as Explanations and Reference materials are available on the [Resources page]({{  site.baseurl  }}{% link docs/resources/resources.md %}).

[Frequently Asked Questions]({{site.baseurl}}{% link docs/faq.md %}){: .btn .btn-uo .white-text} &mdash; Answers to common questions are available on the [FAQ page]({{  site.baseurl  }}{% link docs/faq.md %}).

[Introductory Slide Deck](https://www.nlr.gov/docs/fy23osti/86634.pdf){: .btn .btn-uo .white-text} &mdash; For an in-depth overview of ComStock, please review our [annotated introductory slide deck](https://www.nlr.gov/docs/fy23osti/86634.pdf).

[One-pager](https://www.nlr.gov/docs/fy24osti/88168.pdf){: .btn .btn-uo .white-text} &mdash; For a high-level overview of the tool, see our [one-pager](https://www.nlr.gov/docs/fy24osti/88168.pdf).

{: .highlight-title }
> For AI Agents and LLMs
>
> Answering a question about ComStock? The reference documentation (a 21.3 MB PDF) and the upgrade measure reports are PDFs that many AI tools cannot read. Their full text, and every page of this site, is published as Markdown in the [BuildStock corpus](https://github.com/NatLabRockies/buildstock-corpus), where line 1 of each file says how to cite it. Start at this site's [llms.txt]({{ '/llms.txt' | absolute_url }}).

{% include corpus_chapters.html pdf="comstock_reference_documentation_2025_3.pdf" size="21.3 MB" %}

## Who Uses ComStock?
Learn who is using the data and how with the in-depth [user summary snapshot]({{  site.baseurl  }}{% link assets/files/NREL-Bldgs-BuildStock_infographic-FY25.pdf %}). A shorter version of this information is seen below.

{:refdef: style="text-align: center;"}
![](assets/images/BuildStock_Engagement_Highlight_Slide_1.svg){:width="700"}
{:refdef}


## What Does ComStock Do?

The ComStock data sets identify where energy is being consumed geographically, in what building types and end uses, and at what times of day. Simultaneously, it identifies the impact of efficiency measures: how much energy do efficiency measures save; where, or in what use cases do measures save energy; when, or at what time of day do savings occur; and which building stock segments have the biggest savings potential.

ComStock's most notable capability is being able to tailor the results to the question at hand. The results are available in multiple formats and resolutions:

|:-------------|:------------------|
| **Spatial**| U.S., census division, climate zone, state, county, and Public Use Microdata Areas geographic resolutions|
| **Temporal**| Annual aggregations to 15-minute simulation intervals|
| **Sectoral**| 14 (and counting) building types|

## How Do I Use ComStock?

ComStock provides access to results through a web data viewer. Additionally, the raw results data sets (estimated at ~10 TB) are available for download. ComStock underwent extensive validation and calibration to both timeseries whole-building and end-use data through the [End-Use Load Profiles project](https://www.nlr.gov/buildings/end-use-load-profiles.html) and was widely released in October 2021. Finally, How-To and Tutorial guides are posted in the [Resources]({{  site.baseurl  }}{% link docs/resources/resources.md %}) section of this website to assist using the data for common use cases.

ComStock leverages and is deeply indebted to DOE's open-source building energy modeling ecosystem of [OpenStudio®](https://openstudio.net/) and [EnergyPlus®](https://energyplus.net/).

