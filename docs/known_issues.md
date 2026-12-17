---
layout: default
title: Known Issues
nav_order: 4
---

# Known Issues
{: .fw-500 }

**Last updated: December 17, 2026**

This page summarizes known issues in published ComStock datasets. Select an issue to see its full report, including affected fields and recommendations. Issue numbers and categories follow the [known issues file on OEDI](https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/KNOWN_ISSUES.md), which also covers ResStock. A dash means the issue does not have a number in that file yet.

<div class="ki-filter" id="ki-filter" hidden>
  <label for="ki-release">Filter by affected release</label>
  <select id="ki-release"><option value="">All releases</option></select>
  <span id="ki-count" role="status"></span>
</div>

<table class="ki-table">
  <thead>
    <tr>
      <th colspan="2">Issue</th>
      <th>Affected releases</th>
      <th>Severity</th>
      <th>Status</th>
      <th>Results</th>
    </tr>
  </thead>
  <tbody>
    <tr id="ki-006">
      <td class="ki-id">KI-006</td>
      <td class="ki-issue"><a href="{{ site.baseurl }}{% link docs/resources/explanations/2025_release_3_ca_swh_known_issue.md %}">Service water heating not modeled in California</a><span class="ki-summary">Service water heating fields show zero energy for all California buildings. The effect is largest for hotels and restaurants.</span></td>
      <td class="ki-releases">2025 Release 3</td>
      <td><span class="ki-pill ki-significant">Significant</span></td>
      <td><span class="ki-pill ki-status ki-open"><span aria-hidden="true">&#9679;</span> Open</span></td>
      <td><span class="ki-pill ki-affects">Affects results</span></td>
    </tr>
    <tr id="ki-007">
      <td class="ki-id">KI-007</td>
      <td class="ki-issue"><a href="{{ site.baseurl }}{% link docs/resources/explanations/2025_release_2_packages_known_issue.md %}">Upgrade packages 6 and 9 mislabeled</a><span class="ki-summary">Names for the demand flexibility and geothermal heat pump packages are reversed. The lookup files are corrected, but the results files and Data Viewer are not.</span></td>
      <td class="ki-releases">2025 Release 2</td>
      <td><span class="ki-pill ki-significant">Significant</span></td>
      <td><span class="ki-pill ki-status ki-open"><span aria-hidden="true">&#9679;</span> Open</span><span class="ki-summary">Fixed in 2025 Release 3 (2018 Weather only)</span></td>
      <td><span class="ki-pill ki-affects">Affects results</span></td>
    </tr>
    <tr id="ki-024">
      <td class="ki-id">KI-024</td>
      <td class="ki-issue"><a href="{{ site.baseurl }}{% link docs/resources/explanations/california_known_issues.md %}#underrepresentation-of-hvac-energy-in-california-warehouse-models">California warehouses modeled without HVAC</a><span class="ki-summary">All California warehouse models are effectively unconditioned, so heating, cooling, and ventilation energy is underrepresented.</span></td>
      <td class="ki-releases">2021 Release 1<br>2023 Release 1<br>2023 Release 2<br>2024 Release 1<br>2024 Release 2<br>2025 Release 1</td>
      <td><span class="ki-pill ki-significant">Significant</span></td>
      <td><span class="ki-pill ki-status ki-open"><span aria-hidden="true">&#9679;</span> Open</span></td>
      <td><span class="ki-pill ki-affects">Affects results</span></td>
    </tr>
    <tr id="ki-025">
      <td class="ki-id">KI-025</td>
      <td class="ki-issue"><a href="{{ site.baseurl }}{% link docs/resources/explanations/california_known_issues.md %}#likely-overestimation-of-equipment-power-densities-in-california-models">California equipment power densities likely too high</a><span class="ki-summary">Equipment power densities in most California building types are well above those used in the rest of the country, likely overstating interior equipment energy.</span></td>
      <td class="ki-releases">2021 Release 1<br>2023 Release 1<br>2023 Release 2<br>2024 Release 1<br>2024 Release 2</td>
      <td><span class="ki-pill ki-significant">Significant</span></td>
      <td><span class="ki-pill ki-status ki-open"><span aria-hidden="true">&#9679;</span> Open</span></td>
      <td><span class="ki-pill ki-affects">Affects results</span></td>
    </tr>
    <tr id="ki-026">
      <td class="ki-id">KI-026</td>
      <td class="ki-issue"><a href="{{ site.baseurl }}{% link docs/resources/explanations/california_known_issues.md %}#overestimation-of-ventilation-in-california-models">California ventilation rates too high</a><span class="ki-summary">Per-area and per-occupant outdoor air requirements were added together instead of using the higher of the two, inflating heating and cooling energy.</span></td>
      <td class="ki-releases">2021 Release 1<br>2023 Release 1<br>2023 Release 2</td>
      <td><span class="ki-pill ki-significant">Significant</span></td>
      <td><span class="ki-pill ki-status ki-wontfix"><span aria-hidden="true">&ndash;</span> Will not be changed</span><span class="ki-summary">Fixed in 2024 Release 1</span></td>
      <td><span class="ki-pill ki-affects">Affects results</span></td>
    </tr>
    <tr id="ki-027">
      <td class="ki-id">KI-027</td>
      <td class="ki-issue"><a href="{{ site.baseurl }}{% link docs/resources/explanations/utility_bills_emissions_known_issue.md %}">Utility bills and emissions based on the wrong location</a><span class="ki-summary">Models reused in new locations kept the utility rates and grid region of their original location, so utility bills and electricity emissions may be incorrect.</span></td>
      <td class="ki-releases">2024 Release 2</td>
      <td><span class="ki-pill ki-significant">Significant</span></td>
      <td><span class="ki-pill ki-status ki-open"><span aria-hidden="true">&#9679;</span> Open</span></td>
      <td><span class="ki-pill ki-affects">Affects results</span></td>
    </tr>
    <tr id="ki-028">
      <td class="ki-id">KI-028</td>
      <td class="ki-issue"><a href="{{ site.baseurl }}{% link docs/resources/explanations/aggregate_file_discrepancy_known_issue.md %}">Aggregate files give different national totals</a><span class="ki-summary">Summing aggregate files at different geographic levels gives national totals that differ by up to &plusmn;5%. Neither set is considered more correct.</span></td>
      <td class="ki-releases">2024 Release 2</td>
      <td><span class="ki-pill ki-significant">Significant</span></td>
      <td><span class="ki-pill ki-status ki-open"><span aria-hidden="true">&#9679;</span> Open</span></td>
      <td><span class="ki-pill ki-affects">Affects results</span></td>
    </tr>
    <tr id="ki-029">
      <td class="ki-id">KI-029</td>
      <td class="ki-issue"><a href="{{ site.baseurl }}{% link docs/resources/explanations/2025_release_2_hi_known_issue.md %}">Incorrect Hawaii weather files</a><span class="ki-summary">Hawaii weather files include temperatures below freezing. Do not use this release for analysis in Hawaii.</span></td>
      <td class="ki-releases">2025 Release 2<span class="ki-summary">2012 Weather only</span></td>
      <td><span class="ki-pill ki-significant">Significant</span></td>
      <td><span class="ki-pill ki-status ki-wontfix"><span aria-hidden="true">&ndash;</span> Will not be changed</span></td>
      <td><span class="ki-pill ki-affects">Affects results</span></td>
    </tr>
    <tr id="ki-030">
      <td class="ki-id">KI-030</td>
      <td class="ki-issue"><a href="{{ site.baseurl }}{% link docs/resources/explanations/2025_release_3_packages_known_issue.md %}">Upgrade packages 3 and 4 mislabeled</a><span class="ki-summary">Names for two heat pump and envelope packages are reversed. The lookup files are corrected, but the results files and Data Viewer are not.</span></td>
      <td class="ki-releases">2025 Release 3</td>
      <td><span class="ki-pill ki-significant">Significant</span></td>
      <td><span class="ki-pill ki-status ki-wontfix"><span aria-hidden="true">&ndash;</span> Will not be changed</span></td>
      <td></td>
    </tr>
    <tr id="building-weights">
      <td class="ki-id">&mdash;</td>
      <td class="ki-issue"><a href="{{ site.baseurl }}{% link docs/resources/explanations/2025_releases_1_2_3_building_weights_known_issue.md %}">Building weights overstated</a><span class="ki-summary">Some buildings were counted two or three times, overstating national building counts, floor area, and energy by about 5&ndash;6%, and by up to 76% in the most affected state.</span></td>
      <td class="ki-releases">2025 Release 1<br>2025 Release 2<br>2025 Release 3</td>
      <td><span class="ki-pill ki-critical">Critical</span></td>
      <td><span class="ki-pill ki-status ki-progress"><span aria-hidden="true">&#9684;</span> Fix in progress</span></td>
      <td><span class="ki-pill ki-affects">Affects results</span></td>
    </tr>
    <tr id="fan-motor-efficiency">
      <td class="ki-id">&mdash;</td>
      <td class="ki-issue"><a href="{{ site.baseurl }}{% link docs/resources/explanations/2025_release_3_fan_motor_efficiency_known_issue.md %}">Supply fan motor efficiency too low in older HVAC systems</a><span class="ki-summary">Fan and cooling energy are overestimated and heating energy is underestimated. Savings from upgrades that replace packaged rooftop units are likely overstated.</span></td>
      <td class="ki-releases">2025 Release 3</td>
      <td><span class="ki-pill ki-significant">Significant</span></td>
      <td><span class="ki-pill ki-status ki-progress"><span aria-hidden="true">&#9684;</span> Fix in progress</span></td>
      <td><span class="ki-pill ki-affects">Affects results</span></td>
    </tr>
    <tr id="retail-choice-bills">
      <td class="ki-id">&mdash;</td>
      <td class="ki-issue"><a href="{{ site.baseurl }}{% link docs/resources/explanations/2024_release_1_thru_2026_release_1_retail_choice_electricity_bills_known_issue.md %}">Electricity bills too low in retail choice states</a><span class="ki-summary">Many rates omit the electricity supply charge, so bills in 12 states and the District of Columbia average about 38% too low. Energy use is not affected.</span></td>
      <td class="ki-releases">2024 Release 1<br>2024 Release 2<br>2025 Release 1<br>2025 Release 2<br>2025 Release 3<br>2026 Release 1</td>
      <td><span class="ki-pill ki-critical">Critical</span></td>
      <td><span class="ki-pill ki-status ki-open"><span aria-hidden="true">&#9679;</span> Open</span></td>
      <td><span class="ki-pill ki-affects">Affects results</span></td>
    </tr>
  </tbody>
</table>

<script>
/* Release filter. Options are read from the "Affected releases" column, so new rows need no changes here.
   It reads innerHTML because textContent would run releases separated by <br> together.
   Use block comments only: the site layout puts the page on one line. */
(function () {
  var select = document.getElementById("ki-release");
  var count = document.getElementById("ki-count");
  var rows = Array.prototype.map.call(document.querySelectorAll(".ki-table tbody tr"), function (row) {
    return { row: row, releases: row.querySelector(".ki-releases").innerHTML.match(/\d{4} Release \d+/g) || [] };
  });
  var releases = [];
  rows.forEach(function (item) {
    item.releases.forEach(function (release) {
      if (releases.indexOf(release) === -1) { releases.push(release); }
    });
  });
  releases.sort().reverse().forEach(function (release) {
    select.add(new Option(release, release));
  });
  function applyFilter() {
    var shown = 0;
    rows.forEach(function (item) {
      var match = !select.value || item.releases.indexOf(select.value) !== -1;
      item.row.hidden = !match;
      if (match) { shown += 1; }
    });
    count.textContent = "Showing " + shown + " of " + rows.length + " issues";
  }
  select.addEventListener("change", applyFilter);
  document.getElementById("ki-filter").hidden = false;
  applyFilter();
})();
</script>

## Status

| Status | Meaning |
|---|---|
| **Open** | Still true as of the date above |
| **Fix in progress** | Scheduled work that has not yet landed |
| **Resolved `<date>`** | The fix has landed as of that date. Recorded rather than deleted, so anyone holding an earlier copy of the data or documentation knows what changed |
| **Partially resolved** | Corrected in the new file; the original artifact still carries the defect |
| **Will not be changed** | Permanent, by decision. The workaround is the answer |
| **Inherent** | A property of the data, not a defect to repair |

## Severity

| Level | Meaning |
|---|---|
| **Critical** | Will silently produce wrong or missing results for a common access pattern |
| **Significant** | Affects correctness of results or blocks a documented use |
| **Caution** | Requires a workaround; failure is visible |
| **Informational** | Worth knowing; no action required |

## Results
**Affects results** means that using the published data as is can lead to incorrect results for the affected releases.
