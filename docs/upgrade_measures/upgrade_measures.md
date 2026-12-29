---
layout: default
title: Upgrade Measures
nav_order: 2
has_children: false
has_toc: false
---

# Upgrade Measures
{: .fw-500 }
See the table, below, for a complete list of available upgrade measures and packages in ComStock datasets, including a link to their documentation, and in which dataset release the measure was first included.

The measure documentation describes the modeling methodology, assumptions, relevant ComStock baseline features, and observations from results. The assumptions used for the measures represent one of multiple possible approaches for a technology. They are intended to be reasonable but not necessarily optimal. Assumptions can be modified as our understanding of the technologies improves. The ComStock model is continuously updated with new information, methods, and improved quality assurance/quality control procedures.

New datasets include new upgrade measures as well as updates to the ComStock baseline model. Some dataset releases and new measures are introduced with a webinar presentation. The webinars provide an overview of the ComStock process, high-level national observations for each new upgrade measure, and guidance for accessing various features of the dataset. Though not presented on the release webinar, each new dataset release includes all existing measures from the previous releases.

In ComStock datasets, the upgrades are assigned an "upgrade_id." This ID may change across dataset releases for a given upgrade. We make a **measure_name_crosswalk.csv** file available that relates the universal "Measure ID" in the table, below, and the upgrade_ids for each release. The **measure_name_crosswalk.csv** is available on the OEDI Data Lake, or you can download the latest file, [here][1].

Release webinar recordings and slides can be found at the [bottom of the page](#release-webinar-recordings-and-slides). Please note that webinars are not held for every ComStock dataset release.

**[Join our mailing list](https://www.nlr.gov/buildings/end-use-load-profiles.html#contact)** to receive notifications on upcoming releases and for invitations to the live webinar presentations.

## Measure Documentation and Details

**For AI agents and LLMs:** each document in this table is a PDF or a page of this site. The last column links the same document as Markdown in the [BuildStock corpus](https://github.com/NatLabRockies/buildstock-corpus), pinned to a release tag. Line 1 of each file says how to cite it.

| Measure ID | Measure Name and Documentation Link                                                                                                         | Initial Dataset Release* | Text Version for AI Agents and LLMs |
|------------|---------------------------------------------------------------------------------------------------------------------------------------------|----------------|------|
| env_0001   | [Exterior Wall Insulation]({{site.baseurl}}{% link docs/upgrade_measures/env_ext_wall_insulation.md%})                                      | 2023 Release 1 | {% include corpus_text_link.html measure="env_0001" %} |
| env_0002   | [Roof Insulation]({{site.baseurl}}{% link docs/upgrade_measures/env_roof_insulation.md %})                                                  | 2023 Release 1 | {% include corpus_text_link.html measure="env_0002" %} |
| env_0003   | [Secondary Window System]({{site.baseurl}}{% link docs/upgrade_measures/env_ext_secondary_window.md %})                                     | 2023 Release 1 | {% include corpus_text_link.html measure="env_0003" %} |
| env_0004   | [Window Film]({{site.baseurl}}{% link docs/upgrade_measures/env_window_film.md %})                                                          | 2023 Release 1 | {% include corpus_text_link.html measure="env_0004" %} |
| env_0005   | [Window Replacement]({{site.baseurl}}{% link docs/upgrade_measures/env_ext_window_replacement.md %})                                        | 2023 Release 1 | {% include corpus_text_link.html measure="env_0005" %} |
| env_0006   | [Upgrade Envelope to Latest Code](https://docs.nlr.gov/docs/fy26osti/96598.pdf)                                                             | 2025 Release 2 | {% include corpus_text_link.html pdf="96598.pdf" %} |
| hvac_0001  | [Air-Source Heat Pump Boiler](https://www.nlr.gov/docs/fy24osti/86199.pdf)                                                                  | 2023 Release 1 | {% include corpus_text_link.html pdf="86199.pdf" %} |
| hvac_0002  | [Air-Source Heat Pump Boiler and Natural Gas Boiler Backup](https://www.nlr.gov/docs/fy24osti/87536.pdf)                                    | 2023 Release 2 | {% include corpus_text_link.html pdf="87536.pdf" %} |
| hvac_0003  | [DOAS with Mini Split Heat Pumps]({{site.baseurl}}{% link docs/upgrade_measures/hvac_doas_mshp.md %})                                       | 2023 Release 1 | {% include corpus_text_link.html measure="hvac_0003" %} |
| hvac_0004  | [Heat Pump RTU with Original Fuel Backup](https://www.nlr.gov/docs/fy24osti/87570.pdf)                                                      | 2023 Release 2 | {% include corpus_text_link.html pdf="87570.pdf" %} |
| hvac_0005  | [Heat Pump RTU](https://www.nlr.gov/docs/fy24osti/86585.pdf)                                                                                | 2023 Release 1 | {% include corpus_text_link.html pdf="86585.pdf" %} |
| hvac_0006  | [VRF Heat Recovery with DOAS](https://www.nlr.gov/docs/fy24osti/86103.pdf)                                                                  | 2023 Release 2 | {% include corpus_text_link.html pdf="86103.pdf" %} |
| hvac_0007  | [Demand Control Ventilation](https://www.nlr.gov/docs/fy24osti/86897.pdf)                                                                   | 2023 Release 2 | {% include corpus_text_link.html pdf="86897.pdf" %} |
| hvac_0008  | [Exhaust Air Heat/Energy Recovery](https://www.nlr.gov/docs/fy24osti/87542.pdf)                                                             | 2023 Release 2 | {% include corpus_text_link.html pdf="87542.pdf" %} |
| hvac_0009  | [Economizers](https://www.nlr.gov/docs/fy24osti/86105.pdf)                                                                                  | 2024 Release 1 | {% include corpus_text_link.html pdf="86105.pdf" %} |
| hvac_0010  | [Variable Refrigerant Flow With 25% Upsizing Allowance for Heating](https://www.nlr.gov/docs/fy24osti/89040.pdf)                            | 2024 Release 1 | {% include corpus_text_link.html pdf="89040.pdf" %} |
| hvac_0011  | [Standard Performance Heat Pump Rooftop Unit with New Windows](https://docs.nlr.gov/docs/fy25osti/95006.pdf)                                | 2025 Release 1 | {% include corpus_text_link.html pdf="95006.pdf" %} |
| hvac_0012  | [Improved Fan Scheduling and Control of Outdoor Air During Unoccupied Periods](https://www.nlr.gov/docs/fy24osti/89120.pdf)                 | 2024 Release 1 | {% include corpus_text_link.html pdf="89120.pdf" %} |
| hvac_0013  | [Heat Pump RTU with Exhaust Air Energy Recovery](https://www.nlr.gov/docs/fy24osti/89481.pdf)                                               | 2024 Release 1 | {% include corpus_text_link.html pdf="89481.pdf" %} |
| hvac_0014  | [Advanced Rooftop Unit Control](https://www.nlr.gov/docs/fy24osti/89117.pdf)                                                                | 2024 Release 1 | {% include corpus_text_link.html pdf="89117.pdf" %} |
| hvac_0015  | [Central Ground-Source Water-to-Water Heat Pump](https://www.nlr.gov/docs/fy24osti/89239.pdf)                                               | 2024 Release 1 | {% include corpus_text_link.html pdf="89239.pdf" %} |
| hvac_0016  | [Packaged Water-to-Air Geothermal Heat Pump](https://www.nlr.gov/docs/fy24osti/89131.pdf)                                                   | 2024 Release 1 | {% include corpus_text_link.html pdf="89131.pdf" %} |
| hvac_0017  | [Ground-Coupled Console Water-to-Air Heat Pump](https://www.nlr.gov/docs/fy24osti/89132.pdf)                                                | 2024 Release 1 | {% include corpus_text_link.html pdf="89132.pdf" %} |
| hvac_0018  | [Heat Pump Rooftop Units With Standard Performance](https://www.nlr.gov/docs/fy25osti/89042.pdf)                                            | 2024 Release 2 | {% include corpus_text_link.html pdf="89042.pdf" %} |
| hvac_0019  | [Standard Performance Heat Pump Rooftop Unit with New Roof](https://www.nlr.gov/docs/fy25osti/92618.pdf)                                    | 2024 Release 2 | {% include corpus_text_link.html pdf="92618.pdf" %} |
| hvac_0020  | [Heat Pump Rooftop Units With Higher Compressor Lockout Temperature for Heating][8]                                                         | 2024 Release 2 | {% include corpus_text_link.html pdf="ComStock Measure Doc_HP RTU Higher Compressor Lockout.pdf" %} |
| hvac_0021  | Heat Pump Rooftop Units Compliant With the Commercial Building Heat Pump Technology Challenge Specification**                               | 2024 Release 2 | |
| hvac_0022  | [Ideal Thermal Air Loads](https://www.nlr.gov/docs/fy25osti/92546.pdf)                                                                      | 2024 Release 2 | {% include corpus_text_link.html pdf="92546.pdf" %} |
| hvac_0023  | [Reduced Thermostat Setbacks for Heat Pumps](https://docs.nlr.gov/docs/fy25osti/95002.pdf)                                                  | 2025 Release 1 | {% include corpus_text_link.html pdf="95002.pdf" %} |
| hvac_0024  | [Chiller Replacement](https://docs.nlr.gov/docs/fy25osti/95003.pdf)                                                                         | 2025 Release 1 | {% include corpus_text_link.html pdf="95003.pdf" %} |
| hvac_0025  | [Laboratory-Informed Modeling of Standard Performance Heat Pump Rooftop Units](https://docs.nlr.gov/docs/fy25osti/95119.pdf)                | 2025 Release 1 | {% include corpus_text_link.html pdf="95119.pdf" %} |
| hvac_0026  | [Condensing Gas Boilers](https://docs.nlr.gov/docs/fy25osti/95014.pdf)                                                                      | 2025 Release 1 | {% include corpus_text_link.html pdf="95014.pdf" %} |
| hvac_0027  | [Electric Resistance Boilers](https://docs.nlr.gov/docs/fy25osti/95015.pdf)                                                                 | 2025 Release 1 | {% include corpus_text_link.html pdf="95015.pdf" %} |
| hvac_0028  | [High-Efficiency Rooftop Unit](https://docs.nlr.gov/docs/fy26osti/98224.pdf)                                                                | 2025 Release 3 | {% include corpus_text_link.html pdf="98224.pdf" %} |
| hvac_0029  | [Variable Speed Pumps](https://docs.nlr.gov/docs/fy26osti/98223.pdf)                                                                        | 2025 Release 3 | {% include corpus_text_link.html pdf="98223.pdf" %} |
| hvac_0030  | [Thermostat Setbacks During Unoccupied Periods](https://docs.nlr.gov/docs/fy26osti/98346.pdf)                                               | 2025 Release 3 | {% include corpus_text_link.html pdf="98346.pdf" %} |
| hvac_0031  | [Fan Static Pressure Reset for Multizone VAV Systems](https://docs.nlr.gov/docs/fy26osti/98345.pdf)                                         | 2025 Release 3 | {% include corpus_text_link.html pdf="98345.pdf" %} |
| hvac_0032  | Standard Performance Heat Pump Rooftop Unit with Original Heating Fuel Backup** | 2026 Release 1 |  |
| hvac_0033  | Commercial HVAC Challenge Heat Pump Rooftop Unit, 2027 Specification, with Original Heating Fuel Backup** | 2026 Release 1 |  |
| hvac_0034  | Commercial HVAC Challenge Heat Pump Rooftop Unit, Typical Performance, with Original Heating Fuel Backup** | 2026 Release 1 |  |
| ltg_0001   | [LED Lighting](https://www.nlr.gov/docs/fy24osti/86100.pdf)                                                                                 | 2023 Release 1 | {% include corpus_text_link.html pdf="86100.pdf" %} |
| ltg_0002   | [Lighting Controls](https://docs.nlr.gov/docs/fy26osti/96597.pdf)                                                                           | 2025 Release 2 | {% include corpus_text_link.html pdf="96597.pdf" %} |
| ppl_0001   | [Electric Cooking Equipment](https://www.nlr.gov/docs/fy24osti/89130.pdf)                                                                   | 2024 Release 1 | {% include corpus_text_link.html pdf="89130.pdf" %} |
| ref_0001   | Commercial Refrigeration Equipment Upgrade** | 2026 Release 1 |  |
| gen_0001   | [Photovoltaics With 40% Rooftop Coverage](https://docs.nlr.gov/docs/fy25osti/95004.pdf)                                                     | 2025 Release 1 | {% include corpus_text_link.html pdf="95004.pdf" %} |
| gen_0002   | [Photovoltaics With 40% Rooftop Coverage and Battery Storage][9]                                                                            | 2025 Release 2 | {% include corpus_text_link.html pdf="ComStock Measure Doc_PV with Battery Storage.pdf" %} |
| dr_0001    | [Thermostat Control for Load Shedding](https://www.nlr.gov/docs/fy24osti/89340.pdf)                                                         | 2024 Release 1 | {% include corpus_text_link.html pdf="89340.pdf" %} |
| dr_0002    | [Thermostat Control for Load Shifting](https://www.nlr.gov/docs/fy24osti/89341.pdf)                                                         | 2024 Release 1 | {% include corpus_text_link.html pdf="89341.pdf" %} |
| dr_0003    | [Lighting Control for Load Shedding](https://www.nlr.gov/docs/fy26osti/92502.pdf)                                                           | 2024 Release 2 | {% include corpus_text_link.html pdf="92502.pdf" %} |
| dr_0004    | [Lighting Control for Emission Reduction][10]+                                                                                              | 2024 Release 2 | {% include corpus_text_link.html pdf="ComStock Measure Doc_Lighting Control for Emission Reduction.pdf" %} |
| dr_0005 / dr_0006    | [Thermostat and Lighting Control for Load Shedding](https://www.nlr.gov/docs/fy26osti/92504.pdf)                                  | 2025 Release 1 |
| dr_0007    | [Low Priority Device Switching During Peak Hours][11]+                                                                                      | 2025 Release 1 | {% include corpus_text_link.html pdf="ComStock Measure Doc_Low Priority Device Switching During Peak Hours.pdf" %} |
| dr_0008    | [Dim Lighting During Peak Hours][12]+                                                                                                       | 2025 Release 1 | {% include corpus_text_link.html pdf="ComStock Measure Doc_Dim Lighting During Peak Hours.pdf" %} |
| dr_0009    | Electric HVAC Temperature Setpoint Adjustment During Peak Hours**                                                                           | 2025 Release 1 | |
| dr_0010    | Electric HVAC Preheating by Thermostat Control**                                                                                            | 2025 Release 1 | |
| dr_0011    | Electric HVAC Precooling by Thermostat Control**                                                                                            | 2025 Release 1 | |
| pkg_0001   | [Wall and Roof Insulation and New Windows](https://www.nlr.gov/docs/fy24osti/86599.pdf)                                                     | 2023 Release 2 | {% include corpus_text_link.html pdf="86599.pdf" %} |
| pkg_0002   | [LED Lighting, HP-RTU and ASHP-Boiler](https://www.nlr.gov/docs/fy24osti/86601.pdf)                                                         | 2023 Release 2 | {% include corpus_text_link.html pdf="86601.pdf" %} |
| pkg_0003   | [Wall and Roof Insulation, New Windows, LED Lighting, HP-RTU and ASHP-Boiler](https://www.nlr.gov/docs/fy24osti/86602.pdf)                  | 2023 Release 2 | {% include corpus_text_link.html pdf="86602.pdf" %} |
| pkg_0004   | [LED Lighting, Standard Performance HP-RTU and ASHP-Boiler](https://www.nlr.gov/docs/fy25osti/89126.pdf)                                    | 2024 Release 2 | {% include corpus_text_link.html pdf="89126.pdf" %} |
| pkg_0005   | [HP-RTU + ASHP Boiler + Demand Control Ventilation + Heat/Energy Recovery + Economizers](https://www.nlr.gov/docs/fy24osti/89128.pdf)       | 2024 Release 1 | {% include corpus_text_link.html pdf="89128.pdf" %} |
| pkg_0006   | [Comprehensive Geothermal Heat Pump Package, Hydronic GHP, Packaged GHP, or Console GHP](https://www.nlr.gov/docs/fy24osti/89133.pdf)       | 2024 Release 1 | {% include corpus_text_link.html pdf="89133.pdf" %} |
| pkg_0007   | [Thermostat and Lighting Control for Load Shedding](https://docs.nlr.gov/docs/fy26osti/92504.pdf)                                           | 2025 Release 1 | {% include corpus_text_link.html pdf="92504.pdf" %} |
| pkg_0008   | [Thermostat and Lighting Control for Load Shedding + Photovoltaics With 40% Rooftop Coverage](https://docs.nlr.gov/docs/fy26osti/95013.pdf) | 2025 Release 1 | {% include corpus_text_link.html pdf="95013.pdf" %} |
| pkg_0009   | [Demand Flexibility, Lighting + Thermostat Control, Load Shed for Daily Bldg Peak Reduction](https://docs.nlr.gov/docs/fy26osti/92504.pdf)  | 2024 Release 2 | {% include corpus_text_link.html pdf="92504.pdf" %} |
| pkg_0010   | [Geothermal Heat Pumps + High-Efficiency Envelope Package](https://docs.nlr.gov/docs/fy25osti/95005.pdf)                                    | 2025 Release 1 | {% include corpus_text_link.html pdf="95005.pdf" %} |
| pkg_0011   | [Geothermal Heat Pumps + High-Efficiency Envelope + LED Lighting Package](https://docs.nlr.gov/docs/fy25osti/95009.pdf)                     | 2025 Release 1 | {% include corpus_text_link.html pdf="95009.pdf" %} |
| pkg_0012   | [Photovoltaics With 40% Rooftop Coverage With Roof Insulation](https://docs.nlr.gov/docs/fy27osti/99409.pdf)                                | 2025 Release 2 | {% include corpus_text_link.html pdf="99409.pdf" %} |

*Measures are included in the initial dataset release and all subsequent releases<br>**Measure documentation expected soon<br>+ Pre-publication version is available, publication expected soon

## Supplemental Documentation
[Dispatch Schedule Generation for Demand Flexibility Measures](https://www.nlr.gov/docs/fy24osti/89343.pdf){% include corpus_text_link.html pdf="89343.pdf" before=" (" after=")" label="for AI agents and LLMs: Markdown" %}

## Release Webinar Recordings and Slides
Note: Webinars are not held for every ComStock dataset release.

| Dataset Release | Webinar Recording                                        | Webinar Slides                                         |
|-----------------|----------------------------------------------------------|--------------------------------------------------------|
| 2026 Release 1  | No recording                                             | [Slides][13]                                           |
| 2024 Release 2  | [Recording](https://www.youtube.com/watch?v=QeeD6clu4zo) | [Slides](https://www.nlr.gov/docs/fy25osti/92766.pdf) |
| 2024 Release 1  | [Recording](https://www.youtube.com/watch?v=ffybn3Xzk0E) | [Slides](https://www.nlr.gov/docs/fy24osti/89653.pdf) |
| 2023 Release 2  | [Recording](https://www.youtube.com/watch?v=uA8bThraO_E) | [Slides](https://www.nlr.gov/docs/fy24osti/87746.pdf) |
| 2023 Release 1  | [Recording](https://www.youtube.com/watch?v=7BHQfk6kvso) | [Slides](https://www.nlr.gov/docs/fy23osti/85853.pdf) |


[1]:../../assets/files/measure_name_crosswalk_2026_1.csv
[8]:../../assets/files/ComStock Measure Doc_HP RTU Higher Compressor Lockout.pdf
[9]:../../assets/files/ComStock Measure Doc_PV with Battery Storage.pdf
[10]:../../assets/files/ComStock Measure Doc_Lighting Control for Emission Reduction.pdf
[11]:../../assets/files/ComStock Measure Doc_Low Priority Device Switching During Peak Hours.pdf
[12]:../../assets/files/ComStock Measure Doc_Dim Lighting During Peak Hours.pdf
[13]:../../assets/files/ComStock_2026_Release_1_Slides.pdf
