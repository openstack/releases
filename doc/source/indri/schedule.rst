=============================
2027.1 Indri Release Schedule
=============================

.. note::

   Deadlines are generally the Thursday of the week on which they are noted
   below. Exceptions to this policy will be explicitly mentioned in the event
   description.

1 October, 2026 - 24 March, 2027 (25 weeks)

.. datatemplate::
   :source: schedule.yaml
   :template: schedule_table.tmpl

.. ics::
   :source: schedule.yaml
   :name: Indri

`Subscribe to iCalendar file <schedule.ics>`_

Cross-project events
====================

.. _i-vptg:

PTG (virtual)
-------------

From 12 to 16 October, 2026 we'll have a virtual PTG to plan the
2027.1 Indri release schedule.

.. _i-1:

Indri-1 milestone
-----------------

19 November, 2026 is the Indri-1 milestone. See project-specific notes
for relevant deadlines.

.. _i-cycle-trail:

2026.2 Hibiscus Cycle-Trailing Release Deadline
-----------------------------------------------

All projects following the cycle-trailing release model must release
their 2026.2 Hibiscus deliverables by 3 December, 2026.

.. _i-2:

Indri-2 milestone
-----------------

14 January, 2027 is the Indri-2 milestone. See project-specific notes
for relevant deadlines.

.. _i-mf:

Membership Freeze
-----------------

Projects must participate in at least two milestones in order to be considered
part of the release. Projects made official after the second milestone, or
which fail to produce milestone releases for at least one of the first and
second milestones as well as the third milestone, are therefore not considered
part of the release for the cycle. This does not apply to cycle-trailing
packaging / lifecycle management projects.

.. _i-extra-acs:

Extra-AC freeze
---------------

All contributions to OpenStack are valuable, but some are not expressed as
Gerrit code changes. That allow teams to list active contributors to their
projects and who do not have a code contribution this cycle, and therefore won't
automatically be considered an Active Contributor and allowed
to vote. This is done by adding extra-acs to
https://opendev.org/openstack/governance/src/branch/master/reference/projects.yaml
before the Extra-AC freeze date.

.. _i-final-lib:

Final release for non-client libraries
--------------------------------------

Libraries that are not client libraries (Oslo and others) should issue their
final release during this week. That allows to give time for last-minute
changes before feature freeze.

.. _i-3:

Indri-3 milestone
-----------------

18 February, 2027 is the Indri-3 milestone. See project-specific notes
for relevant deadlines.

.. _i-ff:

Feature freeze
--------------

The Indri-3 milestone marks feature freeze for projects following the
`release:cycle-with-rc`_ model. No featureful patch should be landed
after this point. Exceptions may be granted by the project PTL.

.. _release:cycle-with-rc: https://releases.openstack.org/reference/release_models.html#cycle-with-rc

.. _i-final-clientlib:

Final release for client libraries
----------------------------------

Client libraries should issue their final release during this week, to match
feature freeze.

.. _i-soft-sf:

Soft String Freeze
------------------

You are no longer allowed to accept proposed changes containing modifications
in user-facing strings. Such changes should be rejected by the review team and
postponed until the next series development opens (which should happen when RC1
is published).

.. _i-rf:

Requirements Freeze
-------------------

After the Indri-3 milestone, only critical requirements and constraints
changes will be allowed. Freezing our requirements list gives packagers
downstream an opportunity to catch up and prepare packages for everything
necessary for distributions of the upcoming release. The requirements remain
frozen until the stable branches are created, with the release candidates.

.. _i-rc1:

RC1 target week
---------------

The week of 1 March, 2027 is the target date for projects following the
`release:cycle-with-rc`_ model to issue their first release candidate.

.. _i-hard-sf:

Hard String Freeze
------------------

This happens when the RC1 for the project is tagged. At this point, ideally
no strings are changed (or added, or removed), to give translators time to
finish up their efforts.

.. _i-finalrc:

Final RCs and intermediary releases
-----------------------------------

The week of 15 March, 2027 is the last week to issue release
candidates or intermediary releases before release week. During release week,
only final-release-critical releases will be accepted (at the discretion of
the release team).

.. _i-final:

2027.1 Indri release
--------------------

The 2027.1 Indri coordinated release will happen on Wednesday, 24 March, 2027.

.. _i-cycle-highlights:

Cycle Highlights
----------------

Cycle highlights need to be added to the release deliverables after the
feature freeze to be included in any marketing release messaging.
Highlights may be added after this point, but they will likely only be
useful for historical purposes.

See the `Project Team Guide`_ for more details and instructions on adding
these highlights.

For examples of previous release highlights:
`2025.2 Flamingo Highlights <https://releases.openstack.org/flamingo/highlights.html>`_.
`2026.1 Gazpacho Highlights <https://releases.openstack.org/gazpacho/highlights.html>`_.

.. _Project Team Guide: https://docs.openstack.org/project-team-guide/release-management.html#cycle-highlights


Project-specific events
=======================

Cinder
------

.. _i-cinder-spec-freeze:

Cinder Spec Freeze
^^^^^^^^^^^^^^^^^^

All Cinder Specs for features to be implemented in Indri must be approved by
Friday 20 November 2026 (23:59 UTC).

.. _i-cinder-midcycle-1:

Cinder Midcycle Meeting #1
^^^^^^^^^^^^^^^^^^^^^^^^^^

Two-hour video meeting, 1400-1600 UTC, taking the place of the regular
weekly cinder meeting on Wednesday 2 December 2026.  See the `cinder Indri
weekly meeting agenda etherpad
<https://etherpad.opendev.org/p/cinder-indri-meetings>`_ for details.

.. _i-cinder-driver-deadline:

Cinder New Driver Merge Deadline
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The deadline for merging a new backend driver to Cinder for the Indri
release is Thursday 14 January 2027 (20:00 UTC).  New drivers must be (a) code
complete including unit tests, (b) merged into the code repository, and (c)
must have a 3rd Party CI running reliably.  (The idea is that new drivers will
be included in a release at the second milestone and thus be easily available
for downstream testing, documentation feedback, etc.)

.. _i-cinder-feature-checkpoint:

Cinder New Feature Status Checkpoint
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

If your new Cinder feature requires client support or os-brick changes,
keep in mind that the final Indri release for os-brick is in three weeks,
and the final release for client libraries is in four weeks.  Thus your
Cinder feature should be substantially complete with unit tests by this
time so that any client or os-brick changes can be reviewed, tested, and
merged before 11 February 2027 (for os-brick) or 18 February 2027 (for
client libraries).

.. _i-cinder-midcycle-2:

Cinder Midcycle Meeting #2
^^^^^^^^^^^^^^^^^^^^^^^^^^

Two-hour video meeting, 1400-1600 UTC, taking the place of the regular
weekly cinder meeting on Wednesday 20 January 2027.  See the `cinder Indri
weekly meeting agenda etherpad
<https://etherpad.opendev.org/p/cinder-indri-meetings>`_ for details.

.. _i-cinder-driver-features-declaration:

Cinder Driver Features Declaration
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

New features added to Cinder drivers must be merged at the time of the
OpenStack-wide Feature Freeze, which is coming up in three weeks.  Before
the Cinder meeting this week, you should post a blueprint in Launchpad listing
the Gerrit reviews of features you'd like to land in Indri.  This will help
the team prioritize reviews and give you candid early feedback on whether
the features look ready.  (Note that this is different than driver  bug fixes,
which can be landed up until 4 March 2027 during RC-1 target week.)

.. _i-cinder-ci-checkpoint:

Cinder 3rd Party CI Compliance Checkpoint
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

This is a reminder that in order for a Cinder driver to be considered
'supported' in the Indri release, its third party CI must be running
properly when the Cinder team does a final compliance check around the
time of the third milestone.  See the `Driver Compliance
<https://docs.openstack.org/cinder/latest/drivers-all-about.html#driver-compliance>`_
section of the Cinder Documentation for details.

Nova
----

.. _i-nova-spec-review-day:

Nova Spec Review Day
^^^^^^^^^^^^^^^^^^^^

On 10 December 2026 and 12 January 2027, Nova specifications targeting
2027.1 Indri implementation will be prioritized for reviews by the Nova core
team.

.. _i-nova-spec-soft-freeze:

Nova Spec Soft Freeze
^^^^^^^^^^^^^^^^^^^^^

After 17 December 2026 (23:59 UTC), no new specs or specless blueprints will be
accepted.

.. _i-nova-spec-freeze:

Nova Spec Freeze
^^^^^^^^^^^^^^^^

All Nova specs and specless blueprints for features to be implemented in
2027.1 Indri must be approved by 14 January 2027 (23:59 UTC). This deadline
applies to all feature designs, whether they require a formal spec or not.

.. _i-nova-review-day:

Nova Implementation Review Day
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

On 04 February 2027 and 11 February 2027, Nova prioritized code changes will be
reviewed by the Nova core team.
Manila
------

.. _i-manila-spec-freeze:

Manila Spec Freeze
^^^^^^^^^^^^^^^^^^

All Manila specs targeted to 2027.1 Indri must be approved by the end of
the week.

.. _i-manila-new-driver-deadline:

Manila New Driver Deadline
^^^^^^^^^^^^^^^^^^^^^^^^^^

By the end of the week all new backend drivers for Manila must be substantially
complete, with unit tests, and passing 3rd party CI. Drivers do not have to
actually merge until feature freeze.

.. _i-manila-fpfreeze:

Manila Feature Proposal Freeze
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

All new Manila features must be proposed and substantially completed, with
unit, functional and integration tests by the end of the week. Collaborative
review sessions will happen in the mid cycle, in order to speed up the
review process.

.. _i-manila-bugsquash:

Manila Bugsquash
^^^^^^^^^^^^^^^^

Manila community event promoted to fast-track the closure of bugs.

.. _i-manila-mid-cycle:

Manila Mid Cycle
^^^^^^^^^^^^^^^^

Manila community mid cycle checkpoint on features and deliverables planned
for the release.


2027.2 TC and PTL Elections
===========================

.. _j-election-email-deadline:

2027.2 Election Email Deadline
------------------------------
Contributors that will be in the electorate for the upcoming election
should confirm their gerrit email addresses by this date (February 10th, 2027
at 00:00 UTC). Electorate rolls are generated after this date and ballots will
be sent to the listed gerrit email address.

.. _j-election-nominations:

2027.2 Election Nomination Open
-------------------------------
Candidates interested in serving for the next calendar year (TC), or
development cycle (PTL) should announce their candidacies and platforms during
this period.  Please see the `Election site`_ for specific timing information.

.. _j-election-campaigning:

2027.2 Election Campaigning Open
--------------------------------
The electorate has time to ask candidates questions about their platforms
and debate topics before polling begins.  Please see the `Election site`_ for
specific timing information.

.. _j-election-voting:

2027.2 Election Polling Open
----------------------------
Election polling for open seats on the TC and any required PTL elections.
Please see the `Election site`_ for specific timing information.

.. _j-election-close:

2027.2 Election Polling Closes
------------------------------
All polls close in the 2027.2 Election and results announced.  Please see the
`Election site`_ for specific timing information.

.. _Election site: https://governance.openstack.org/election/
