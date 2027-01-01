# Sentinel search and download workflow with sentinelsat

> **Evidence boundary.** This page is design guidance, not a validated live
> run. The only runnable pattern in this repository is the offline
> scene-metadata fixture in `examples/pattern.py`, which needs no package,
> account, or network. The README records sentinelsat 1.2.1 as import- and
> version-verified historically; live Copernicus authentication, catalogue
> compatibility, and downloads are unverified here, and the service landscape
> has changed since that version, as described below.

## First, check which catalogue you are actually talking to

Sentinelsat was written against the Copernicus Open Access Hub (SciHub).
That hub was retired and replaced by the Copernicus Data Space Ecosystem,
which exposes different interfaces, including OData and STAC catalogue APIs
and a different authentication flow. Before building anything on a pinned
sentinelsat version, confirm which endpoint it targets and whether that
endpoint still accepts its requests; a client that imports cleanly can still
be talking to a service that no longer exists. If the pinned version cannot
speak to the current ecosystem, treat this page's workflow — query design,
metadata handling, download bookkeeping — as the portable part, and expect
to reimplement the transport against the current catalogue API or a
maintained client. Never discover this incompatibility halfway through a
production download job.

## Designing a query

A useful Sentinel query constrains four things: geography, time, product
type, and quality. Geography is a footprint polygon, usually your area of
interest buffered slightly so scenes that only clip the edge are a deliberate
choice rather than an accident. Time is an acquisition date range, kept as
narrow as the analysis allows, because wide ranges return long result lists
that tempt people into downloading first and filtering later. Product type
must match the analysis: for Sentinel-2, Level-1C top-of-atmosphere products
and Level-2A surface-reflectance products are different inputs with
different processing assumptions, and mixing them in one time series without
noting it corrupts comparisons. Quality filtering is usually a maximum
cloud-cover percentage, but scene-level cloud cover is a coarse statistic:
a scene at twenty percent cloud can still have the cloud exactly over your
study area, so treat the filter as a shortlist step, not a guarantee.

In sentinelsat's query model these become keyword arguments on the API
object's query method — footprint, date range, platform name, product type,
and a cloud-cover range — returning a dictionary of product metadata keyed
by product identifier. Convert that result into a table immediately (the
library offers a GeoDataFrame conversion) and inspect it before downloading
anything: count scenes per month, check tile identifiers against your area,
look at cloud distribution, and confirm acquisition times are what you
expect. The offline fixture in this repository normalizes exactly the
fields you should be inspecting — title, acquisition date, platform, and
cloud percentage — into a flat record, which is the shape to log for every
candidate scene, downloaded or not.

## Download bookkeeping

Sentinel products are large, and downloads fail in ordinary ways: network
drops, quota limits, products that must be retrieved from long-term archive
before they can be downloaded at all. Design the job so it is resumable and
auditable. Record a manifest before downloading: product identifier, title,
sensing time, tile, cloud cover, expected size, and the checksum the
catalogue publishes. Download into a staging directory, verify each
product's checksum after transfer, and only then move it into the archive
layout your processing expects. A product that fails checksum is deleted
and re-queued, never processed. Keep the manifest with the data; months
later it is the only reliable answer to "which scenes, from which catalogue
query, produced this result."

Check online status before assuming a download will start. Archived
products may need an offline-retrieval request and a wait before they become
downloadable, and polling aggressively helps nobody. Build the wait into
the schedule, with backoff, and surface "waiting on archive retrieval" as a
distinct job state rather than a generic failure. Respect the provider's
concurrency and quota limits; parallel downloads beyond the allowed number
of simultaneous connections produce errors that look like corruption.

Storage planning is part of the workflow. A single Sentinel-2 Level-2A
product is on the order of a gigabyte, so a year of five-day revisits over
several tiles is a serious volume. Decide retention before the first bulk
download: which products are kept, which are reduced to analysis-ready
extracts and deleted, and where the manifest lives after deletion.

## Validation and failure modes

Validate at three points. After the query, sanity-check counts and coverage
against expectations for the revisit cycle; a missing month usually means a
query error or a catalogue gap, and either deserves investigation before
analysis. After download, checksum verification plus a quick open of each
product with your raster tooling catches truncated transfers. After
processing, confirm the scenes you actually used match the manifest, so
silent substitutions cannot enter a time series.

Expect these failures: credentials that work in a browser but not through
the API because the account was never activated for data access, product
titles changing format between processing baselines, duplicate scenes from
overlapping orbits inflating counts, and cloud-cover metadata that disagrees
with what the imagery shows. Each is manageable if the manifest and query
parameters are recorded; each is miserable if the only record is a directory
of files.

## Credentials, licensing, and security

Catalogue credentials belong in environment variables or a secret manager,
read at runtime, never committed, never printed in logs, and never embedded
in a shared notebook. Use a dedicated account for automated jobs where the
provider allows it, so rotation does not break personal access. Sentinel
data itself is free and open under the Copernicus data policy, with
attribution requirements; record the required attribution in your outputs
and check the current terms rather than assuming. Finally, treat download
scripts as network clients: pin the library version, verify TLS, and be
wary of any instruction to disable certificate verification to make a
catalogue call succeed — that trade is never worth it.
