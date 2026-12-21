---
layout: default
title: School HVAC Setpoint Schedules Do Not Follow the School Calendar in ComStock 2026 Release 1
parent: Resources
nav_order: 10
---

# Issue Report: School HVAC Setpoint Schedules Do Not Follow the School Calendar in ComStock 2026 Release 1

## Summary of Issue
In ComStock primary and secondary school models, the heating and cooling setpoint schedules do not follow the school calendar. School zones are held at occupied setpoints on weekends, on holidays, and through the summer, which likely overstates school heating and cooling energy.

## Status
Impacts primary school and secondary school building models in ComStock 2026 Release 1. This issue will be fixed in a future ComStock dataset release.

## Details
The heating and cooling setpoint schedules in these models have no summer or holiday period, and on weekends they repeat the weekday hours. The other schedules do follow the calendar: occupancy, lighting, and plug load schedules drop in summer (classroom occupancy peaks at 10%) and are mostly zero on weekends and holidays. As a result, HVAC systems condition empty school buildings as though they were occupied. This is unintended.

## Impacts on Energy Results
Heating and cooling energy in primary and secondary schools is likely overstated. Other building types and other end uses are not affected.

## Recommendations
Treat heating and cooling energy for primary and secondary schools as likely overestimates until the issue is fixed, and use the latest ComStock dataset release once it is available.
