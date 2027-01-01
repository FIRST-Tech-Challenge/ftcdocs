.. meta::
   :title: FTC NiMH Battery Guide and Whitepaper
   :description: A beginner-friendly guide to the 12V NiMH batteries used in FIRST Tech Challenge, covering battery basics, connectors, charging, charge cycling, internal resistance, storage, fuses, and vendor recommendations.
   :keywords: FTC Docs, FIRST Tech Challenge, FTC, battery, NiMH, charging, charger, charge cycling, internal resistance, voltage sag, fuse, XT30, Tamiya, Anderson Powerpole, battery storage

FTC NiMH Battery Guide and Whitepaper
=====================================

.. contents:: What's inside
   :local:
   :depth: 1
   :backlinks: none

About this guide
----------------

This guide helps *FIRST* Tech Challenge (FTC) teams understand, troubleshoot,
care for and maintain the :term:`battery <Battery>` that powers their robot. It assumes no
background in electronics or robotics. Each idea is explained before it is
used, and there is a :ref:`glossary <battery guide glossary>` at the end.

The information within this document may or may not be 100% technically
accurate, may not be 100% complete, and should not be relied upon to make any
definitive argument to anyone regarding the performance, viability, or
correctness of any battery. This document serves as a guide for the reader to
better understand their battery, and thus may completely miss discussing things
that the author(s) deem "common knowledge" (though it is the intent of this
guide to start as low-level as possible). This guide reflects the authors'
experiences and vendor guidance as of January 2027. If anything here conflicts
with the :term:`Competition Manual` or your battery vendor's instructions, follow
those. Products mentioned are NOT endorsements. AI tools helped edit and
organize this guide; the authors drafted and reviewed all content. Yes, if you
want to challenge the contents of this document please do your own research
first and do what you feel is best (you will anyway, let's be honest).

This document was co-authored in partnership with *FIRST* by Danny Diaz and
Jason Bottino, captain of FTC Team 21689, Team Tesseract (New Hampshire, USA).
The guide began as a shared project to give every team, especially new ones,
one clear reference for battery care.

.. _battery guide quick start:

Quick start: the essentials
---------------------------

If you read only one section, read this one. The later sections explain the
reasoning behind these claims.

- **They're all the same.** All FTC legal batteries are effectively the same,
  with the exception of minor battery cell differences which vary with each
  manufacturing batch. No vendor battery is "best", just choose your preferred
  form factor and connector type for your robot.
- **Follow the vendor's instructions first.** This document details the
  experiences of the authors and general community advice. However, sometimes
  this differs from the vendor's advice. The authors recommend that you always
  charge, discharge, and store a battery the way its maker recommends (even if
  it sounds odd). See :ref:`Appendix A <battery guide vendor recommendations>`.
- **Never charge above 3A and never leave a charging battery unattended.** No,
  never ever leave an FTC NiMH battery charging unsupervised overnight.
- **Avoid heat.** Let a warm battery cool to room temperature before you charge
  it.
- **Don't run a battery flat.** Aim to stop at about 10V (read at rest). Going
  lower can damage your battery.
- **Never put a battery that has dropped below 8V on a standard charger.** The
  charger may even actively prevent you from charging with it. See
  :ref:`Recovering a very low battery <battery guide low battery recovery>`.
- **Prepare every new battery.** Label it, charge cycle it (fully charge and
  slowly discharge it a few times), then measure and record its internal
  resistance (a sign of its health).
- **Charge as close to use as you reasonably can.** Batteries slowly lose
  charge while sitting. A battery charged a week ago will likely not be as
  energetic as a battery charged an hour ago.
- **Start each season with maintenance.** Charge cycle the battery, replace the
  fuse, check the label, look for damage and measure internal resistance.
- **Store batteries partly charged,** between 12.0V and 12.5V, somewhere cool
  and dry. Check them every 1 to 3 months and bring them back up to the
  12.0V-12.5V level as needed.

.. _battery guide basics:

Battery basics
--------------

The standard FTC battery
^^^^^^^^^^^^^^^^^^^^^^^^

Since at least 2008, the official FTC robot battery has been a 12V, 3000mAh,
10-cell NiMH pack with a replaceable 20A :term:`fuse <Fuse>` built into its wiring. Here is
what each part of that description means:

- **12V (volts):** Voltage is the electrical "pressure" that pushes electricity
  through a circuit. More voltage means motors have more power available.
- **3000mAh (milliamp-hours):** This is the capacity, or the total charge the
  battery can deliver. In practice, a fully charged pack can run moderate robot
  loads for multiple :term:`matches <Match>`.
- **10-cell:** The pack is 10 small batteries, called cells, connected end to
  end ("in series") so their voltages add up. Each cell is 1.2V, and 10 × 1.2V
  = 12V.
- **NiMH:** Nickel-metal hydride, the type of chemistry inside the cells.
- **20A (amps) fuse:** Current is the flow rate of electricity, measured in
  amps. A fuse is a safety part that breaks the circuit if too much current
  flows.

All FTC batteries are virtually the same, except perhaps for random variances
in batches of battery cells, so there is no measurable technical reason to call
one better than another. Asking which is best is like asking parents which
child they like best: they may have a favorite, but don't expect data. The real
differences are :ref:`shape and connector <battery guide shapes and
connectors>`.

Reading a battery's voltage
^^^^^^^^^^^^^^^^^^^^^^^^^^^

The "12V" on the label is a *nominal* value, meaning a name for the battery
rather than a measurement. The actual voltage changes as the battery charges,
drains and works. Each cell is meant to operate between 1V and 1.5V, and may
briefly read above 1.6V while charging.

.. list-table:: What a 12V NiMH pack's voltage tells you
   :header-rows: 1
   :stub-columns: 1
   :widths: 20 20 60

   * - Whole pack
     - Each cell
     - What it means
   * - Above about 14V
     - Above 1.4V
     - Not "real" stored energy. This is *surface charge*: charge the battery
       has not yet absorbed.
   * - 13.5V to 14V
     - 1.35V to 1.40V
     - A fully charged battery at rest, on average. Honestly anything above
       13V is a fully charged battery.
   * - 12.0V to 12.5V
     - 1.20V to 1.25V
     - The target for :ref:`storage <battery guide storage>`.
   * - 10V
     - 1.0V
     - The recommended stopping point. Below this, lasting damage becomes more
       likely.
   * - 9V
     - 0.9V
     - The lowest voltage REV Robotics and goBILDA recommend.
   * - 8V
     - 0.8V
     - The absolute limit given by Pitsco and Wattos. Below this, never use a
       standard charger.

The limits in this table are for a battery at rest. Brief dips below 9V under
heavy load are normal.

Going below 1V per cell has serious consequences. Crystals form more quickly
inside the cell and reduce its performance. The cell's voltage can then fall
rapidly toward 0V, and the cell may *reverse polarity*, meaning its positive
and negative ends swap. A reversed cell drags down the entire pack until it is
no longer useful in FTC, and the damage is permanent.

.. _battery guide voltage sag:

Voltage sag and internal resistance
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Every battery resists the flow of its own electricity. This *internal
resistance* (often shortened to IR) wastes some of the battery's voltage
whenever current flows. The more current the robot demands, the more voltage is
lost. The temporary drop is called *voltage sag*.

Demand jumps when :term:`motors <DC Motor>` accelerate hard, when several mechanisms run at once,
or when a motor *stalls* (is powered but cannot turn). A drained or heavily
loaded pack can sag well below 12V. On the robot, that looks like:

- sluggish motors
- unexpected restarts, when the :term:`Robot Controller` (the robot's main computer)
  momentarily loses power
- inconsistent performance in :term:`autonomous <Autonomous>`, when the robot runs on its own
  program

Internal resistance rises with age and heavy use, so sag gets worse as a
battery wears out. That makes it one of the most reliable signs of battery
health. :ref:`Measuring battery health <battery guide measuring health>`
explains how to measure it.

Charge rate and C-rate
^^^^^^^^^^^^^^^^^^^^^^

*Charge rate* is the current a charger pushes into the battery, in amps. A
higher rate charges faster but makes more heat. Some vendors give limits as a
*C-rate*, which compares current to capacity. For a 3000mAh battery, 1C is 3A.

Inside a cell
^^^^^^^^^^^^^

In the crudest terms, a NiMH cell is a vented metal can holding a tightly
rolled "jelly roll" composed of two metal sheets separated by a sponge soaked
in liquid. The sheets are the *electrodes*, one of nickel hydroxide and one of
a metal alloy that absorbs hydrogen. The liquid is the *electrolyte*, which
lets the two electrodes react. The vent releases gas if/when pressure builds
up.

Most of the advice in this guide protects one of these parts. Heat dries out
the electrolyte, crystals clog the electrodes, and the sponge breaks down over
time.

.. _battery guide why nimh:

Why FTC uses NiMH batteries
---------------------------

NiMH is not the highest-performing battery available. It is the most
appropriate one for FTC. It stores enough energy for the robot, is inexpensive
and robust, tolerates the charging and handling mistakes that are inevitable at
a competition, and is safe for students to handle with minimal training. A
program open to teams of every experience level needs a battery that works
reliably without expert care.

A short history
^^^^^^^^^^^^^^^

NiMH batteries were developed in the late 1980s to replace nickel-cadmium
(NiCd) batteries, and became widespread through the 1990s and 2000s. The main
goal was to eliminate cadmium, a toxic heavy metal that made NiCd batteries an
environmental problem to manufacture and dispose of. NiMH also offered more
capacity and less *memory effect* (:ref:`explained under Memory effect <battery
guide memory effect>`). It became the dominant rechargeable battery for
consumer electronics and high-drain uses until lithium batteries matured.

NiCd and NiMH are both nickel-based, so they are sometimes grouped as "NiXX".
The grouping is useful when talking about how they are charged and how a
charger can tell they are full.

How NiMH compares
^^^^^^^^^^^^^^^^^

Lithium-ion (Li-ion) and lithium-polymer (LiPo) are the lithium batteries found
in many modern robots.

.. list-table:: NiMH compared with other rechargeable batteries
   :header-rows: 1
   :stub-columns: 1
   :widths: 18 33 31 40

   * -
     - NiMH (used in FTC)
     - NiCd (older)
     - Lithium (LiPo, Li-ion)
   * - Energy stored for its size and weight
     - More than NiCd
     - Lowest of the three
     - Significantly more than NiMH
   * - Power under load
     - Enough for an FTC robot; noticeable sag
     - Handles higher peak current than NiMH
     - LiPo delivers much higher current with less sag
   * - Loses charge while sitting
     - Faster than NiCd and most other types
     - Slower than NiMH
     - Slowest of the three
   * - Charge cycles before wearing out
     - Fewer than NiCd
     - More than NiMH
     - Li-ion: usually more than NiMH. LiPo: about the same
   * - Memory effect
     - Slight
     - Strong; needed full discharges before recharging to keep its capacity
     - None that matters in normal use
   * - Materials
     - No cadmium; water-based electrolyte
     - Toxic cadmium (negative electrode)
     - Highly flammable electrolyte
   * - If overcharged or damaged
     - Tolerates small overcharge currents. May heat up, vent, deform or leak,
       but fails softly
     - More forgiving than NiMH, but can still vent or leak toxic material
     - Can puff up, enter thermal runaway or ignite; also if over-discharged
   * - Charging
     - Simple and forgiving; no balance charger needed
     - Similar to NiMH
     - LiPo needs a balance charger, strict voltage limits and careful handling

A *balance charger* makes sure every cell in a LiPo pack reaches the same
voltage. It adds cost and complexity, and the required care is hard to enforce
consistently across hundreds of teams in a pit area. In short, LiPo wins on
performance; NiMH wins on safety and simplicity. NiCd is not used in FTC, or in
most modern products, because of its cadmium and memory effect.

What keeps these batteries safe
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Safety is the foundation of how FTC chooses and manages batteries. It relies on
three layers of protection.

Stable chemistry
""""""""""""""""

*Thermal runaway* is a dangerous loop in which a battery heats up faster than
it can cool, and the heat triggers reactions that make still more heat. NiMH
batteries rarely experience it, even when damaged, for these reasons:

- Their water-based electrolyte inhibits burning. Lithium batteries use
  flammable electrolytes.
- Their relatively low power density limits how quickly energy is released when
  something goes wrong.
- If a thermal event did occur, it would not sustain itself as it can in a
  lithium battery. The water-based electrolyte dampens the reaction, and the
  battery typically extinguishes itself quickly.

A physically abused NiMH cell can deform or leak, usually without catching
fire. A damaged LiPo pack can behave dangerously.

Built-in hardware protection
""""""""""""""""""""""""""""

- **Fuse:** Every competition battery must have a 20A fuse in its wiring to
  protect against short circuits on the robot. A *short circuit* is an
  unintended path that lets a very large current flow.
- **Pressure vents:** Each cell has a vent that releases internal gas before
  pressure reaches a dangerous level.

Competition rules
"""""""""""""""""

- Teams may not charge at more than 3A, which is well within the safe range for
  these packs. Some vendors set lower limits.
- Charging connectors must be polarized and match the battery. Alligator clips
  are not allowed.
- Chargers must meet established industry safety specifications.
- Unattended charging is strictly prohibited. Teams must actively monitor
  batteries the whole time they are charging.

.. _battery guide shapes and connectors:

Battery shapes and connectors
-----------------------------

Because the packs are otherwise so similar, choose a battery by whether it fits
your robot and which connector it has.

Shapes
^^^^^^

FTC has adopted three shapes, or *form factors*. Each is a different
arrangement of the same 10 cells in a soft plastic sleeve.

.. list-table:: FTC battery shapes
   :header-rows: 1
   :stub-columns: 1
   :widths: 14 34 22 30

   * - Shape
     - Arrangement
     - Size
     - Vendors (connector)
   * - Rectangular
     - Two rows of five cells
     - 115 × 45 × 55 mm
     - Pitsco (Tamiya), Studica (PowerPole), Wattos (XT30), Matrix/goBILDA
       (Tamiya; discontinued)
   * - Slim / Flat
     - Two rows of five, with the cells turned to make a flatter pack
     - 113.5 × 90.5 × 23 mm
     - AndyMark (XT30), REV Robotics (XT30)
   * - Nested
     - Roughly two rows of five, slightly offset to make a narrower, longer
       pack that nests inside goBILDA U-channel
     - 124 × 43 × 47.8 mm
     - goBILDA only (XT30)

.. grid:: 1 2 2 3
   :gutter: 2

   .. grid-item-card::
      :class-header: sd-bg-dark font-weight-bold sd-text-white
      :class-body: sd-text-left body

      Slim/Flat 12V Battery

      ^^^

      .. figure:: images/flatpack_battery.jpg
         :align: center
         :alt: REV Robotics flat pack battery with fuse
         :width: 80 %

      +++

      REV Robotics (REV-31-1302)

   .. grid-item-card::
      :class-header: sd-bg-dark font-weight-bold sd-text-white
      :class-body: sd-text-left body

      Square 12V Battery

      ^^^

      .. figure:: images/rectangular_battery.jpg
         :align: center
         :alt: Studica 12V Square battery with fuse
         :width: 80 %

      +++

      Studica (SKU: 70025)

   .. grid-item-card::
      :class-header: sd-bg-dark font-weight-bold sd-text-white
      :class-body: sd-text-left body

      Nested 12V Battery

      ^^^

      .. figure:: images/nested_battery.jpg
         :align: center
         :alt: goBILDA Nested 12V Battery with fuse
         :width: 80 %

      +++

      goBILDA (SKU: 3100-0012-0020)

Mounting
^^^^^^^^

Mount the battery securely so it can't move or fall out in a collision (or you
know, just driving around). Keep it away from moving parts and sharp edges,
make sure nothing pulls on the connector (strain relief), and make sure it is
easily accessible for changing.

Connectors
^^^^^^^^^^

The connector is the plug that joins the battery to the robot. You can use any
type if your robot has the matching connector or an adapter. It is also legal
to change a battery's connector, but your chargers, power switches and other
connections may then need changing too.

.. list-table:: FTC battery connectors at a glance
   :header-rows: 1
   :stub-columns: 1
   :widths: 14 28 28 30

   * - Connector
     - Current limit
     - Strengths
     - Weaknesses
   * - Tamiya
     - Rated up to 20A; in practice about 15A continuous at 12V
     - Common on RC (radio-controlled) vehicles and airsoft guns
     - Least reliable. Overheats and develops bad connections. **Not
       recommended for FTC.**
   * - XT30
     - 15A continuous on 18AWG wire; 20A on 16AWG; 30A momentary
     - Compact. The most common connector on FTC batteries
     - Pins lose their spring and compress over time
   * - Anderson PowerPole
     - Depends on contact and wire size; the PP15/45 series is rated up to 55A
     - Generally considered the best overall, and traditionally the most
       reliable when assembled properly
     - Larger, costs more to buy and assemble, and more prone to user error in
       construction

*AWG* (American Wire Gauge) is a wire-thickness scale. A lower number means a
thicker wire that can carry more current. In FTC, 16AWG or 18AWG is typical for
motor wires, and :term:`servo <Servo>` wires you make yourself must be at least 22AWG.

Tamiya
""""""

`Tamiya connectors <https://en.wikipedia.org/wiki/Tamiya_connector>`__ are
two-pin plugs, almost always in white or opaque white plastic, and *keyed*,
meaning shaped so they fit only one way. The Tamiya Corporation popularized
them. They are not Molex connectors, but compatible Molex parts are commonly
used.

Above about 15A continuous, heat and voltage drop become a problem. The metal
parts, usually the barrel contacts, expand with heat and the connection quickly
fails. You will find this connector on the `Pitsco TETRIX MAX 39057 battery
<https://www.pitsco.com/products/tetrix-12-volt-rechargeable-nimh-battery-pack>`__,
where it is an incredibly common cause of power failure, and on the
discontinued `Matrix 12V battery from goBILDA
<https://www.gobilda.com/matrix-12v-3000mah-nimh-battery/>`__, where it fails
less often.

XT30
""""

The `Amass XT30 <https://www.amassconnectors.com/pages/products-3g.html>`__ is
a compact, keyed, two-pin connector with a yellow or black nylon (polyamide)
shell and gold-plated brass contacts. It is Amass's third-generation design,
and is meant only for 16AWG and 18AWG wire.

Each pin is split into four springy prongs, or *tines*, that press against the
socket. That spring both carries the power and holds the plug together. Over
time, heat, vibration and sideways force bend the tines permanently inward. The
plug becomes easier to pull loose, its resistance rises causing overheating,
and the tines don't make adequate contact leading to intermittent power loss.

Some teams add retaining clips to hold the plugs together, but this should not
be done. Clips don't `fix the compressed/bent tines
<https://docs.revrobotics.com/duo-control/troubleshooting-the-control-system/expansion-hub-troubleshooting#xt30-pins-are-compressed>`__,
nor the worn contacts, and they hide the problem from anyone trying to diagnose
it. When replacing a connector, use only genuine Amass XT30s with "AMASS"
imprinted on them. Fakes are plentiful and fail in unexpected ways.

Anderson PowerPole
""""""""""""""""""

The `Anderson PowerPole
<https://www.andersonpower.com/what-are-powerpole-connectors/>`__, made by
Anderson Power Products, is a modular connector for DC or AC power. It has no
male or female side: identical housings snap together with dovetail joints, so
the same plug works on both ends of a cable. Pairing the color-coded housings
generally keeps positive and negative the right way round. Flat spring contacts
wipe themselves clean each time you connect them, and resist vibration.

Most failures come from assembly:

- a poor *crimp*, where the contact is squeezed onto the wire
- a contact not fully inserted into its housing
- housings that separate under stress because they were not bonded together
  (sonically or chemically)

PowerPole was the recommended replacement for the Tamiya on the Pitsco TETRIX
MAX battery. The only legal battery sold with PowerPoles already fitted is the
`Studica 70025
<https://www.studica.com/12v-3000mah-nimh-battery-pack-pp45-ares>`__. Use only
genuine Anderson parts. Fakes are plentiful, less reliable, and convincing
enough to fool legitimate vendors at times. See `how to spot fake PowerPoles
<https://universityofstuff.com/amateur-radio/power/how-to-spot-fake-anderson-powerpoles/>`__.

.. grid:: 1 2 2 3
   :gutter: 2

   .. grid-item-card::
      :class-header: sd-bg-dark font-weight-bold sd-text-white
      :class-body: sd-text-left body

      XT30 Connector

      ^^^

      .. figure:: images/xt30.jpg
         :align: center
         :alt: XT30 male and female connectors with red/black wires
         :width: 80 %

      +++

      XT30 M/F 

   .. grid-item-card::
      :class-header: sd-bg-dark font-weight-bold sd-text-white
      :class-body: sd-text-left body

      Anderson PowerPole

      ^^^

      .. figure:: images/powerpole.jpg
         :align: center
         :alt: PowerPole contacts and housings, and assembled units
         :width: 80 %

      +++

      PowerPole (Components)

   .. grid-item-card::
      :class-header: sd-bg-dark font-weight-bold sd-text-white
      :class-body: sd-text-left body

      Tamiya Connector

      ^^^

      .. figure:: images/tamiya.jpg
         :align: center
         :alt: Tamiya male and female, with red and black wires
         :width: 80 %

      +++

      Tamiya M/F

.. _battery guide charging:

Charging
--------

Charging a battery properly gets the most from it and extends its life. The
most important rule is to follow the vendor's instructions. Many batteries are
sold in kits with a matching charger, and the vendor's advice is based on that
charger. :ref:`Appendix A <battery guide vendor recommendations>` lists the
advice for each battery.

How a charger knows the battery is full
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

You can't tell that a NiMH battery is full from its voltage alone. The "full"
voltage changes with the charge rate, internal resistance, wear on the
electrolyte and electrodes, and other factors. Chargers watch for a telltale
sign instead:

#. As a cell charges, its voltage steadily rises.
#. When the cell is 100% full, the extra energy has nowhere to go. It turns
   into heat and oxygen gas.
#. The sudden heat and pressure lower the cell's internal resistance. Because
   the charger holds the current steady, the voltage dips slightly, by about 3
   to 5mV (thousandths of a volt) per cell when charging at 1A.
#. The charger detects the dip and stops.

This dip is called *negative delta-V* ("a drop in voltage") or the *NiXX peak*.
It is very weak at low charge rates and clearer at higher ones. Even at 1A,
many chargers miss it entirely. They then fall back on a timer, which can
overcharge the battery.

Choosing a charge rate
^^^^^^^^^^^^^^^^^^^^^^

Choosing a rate is a compromise. A high rate makes more heat; a low rate makes
the "full" signal harder to detect.

#. **Use the vendor's recommended rate and charger.** This comes first, even if
   it differs from the general advice below.
#. **Never exceed 3A or your vendor's limit, whichever is lower.** Pitsco, for
   example, allows only 0.9A. FTC batteries are safe to charge up to 3A, but
   slower is better for long life. A rate at or near 1A is frequently
   recommended.
#. **If you don't know how well your charger detects small dips, use 1.5A to
   2.0A**, provided the vendor allows it. This is the "sweet spot" for reliable
   detection on a 3000mAh battery.

Keep it cool
^^^^^^^^^^^^

Heat is a battery's single worst enemy. It makes the cell expand, degrades the
electrolyte, speeds up gas production and causes early venting. NiMH cells are
built to vent excess gases safely, but venting is not harmless: each time, the
electrolyte loses moisture and the battery wears a little more. Batteries
naturally warm up during use and charging. The goal is to keep the heat low and
brief.

- **Never charge a hot battery.** Charging adds more heat at once, causing
  excessive venting and wear. Let it cool to room temperature first.
- **Let batteries cool when not in use, if you can.** Some teams time charging
  to finish just before a match, because a warm battery has slightly lower
  internal resistance and gives the robot a bit more "pep". The match then
  heats the battery further, which can shorten its life. Sometimes this is
  unavoidable and sometimes it is deliberate, but know the cost.

.. _battery guide low battery recovery:

Recovering a very low battery
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. warning::

   Never charge a battery that has dropped below 8V with a standard charger.

Some chargers, such as goBILDA's, refuse to charge a battery below a certain
voltage, usually 8V; at this point the battery pack might be unrecoverable. If
the cells are only moderately reversed, a smart charger set to an ultra-low
0.25A for an extended time may be able to slowly bring the battery cell voltage
up and (somewhat) reverse the damage. However, if the battery cell has vented
or has shorted after being reversed, the damage is likely irreversible.

Smart chargers
^^^^^^^^^^^^^^

A *smart charger* lets you adjust settings such as charge rate, and may offer
extra features. In the table, "measures IR" means it can measure internal
resistance, and "charge cycles" means it can run the procedure in :ref:`Charge
cycling <battery guide charge cycling>`. These are a few of the most common in
FTC.

.. list-table:: Common smart chargers
   :header-rows: 1
   :stub-columns: 1
   :widths: 26 14 16 44

   * - Charger
     - Batteries at once
     - Measures IR
     - Notes
   * - Hitec RDX2 200
     - 2
     - Yes
     - Charge cycles. XT60 ports; adapters are included when bought from
       `goBILDA <https://www.gobilda.com/battery-chargers>`__ or `AndyMark
       <https://www.andymark.com/products/rdx2-200-2-port-xt30-ftc-battery-charger>`__.
   * - `Tektite Charge 2B <https://tektitebiz.com/product/charge-2b/>`__
     - 2
     - Yes
     - Compact. Runs from several DC sources, including USB-PD (USB Power
       Delivery), so it suits isolated spaces.
   * - `Tektite Charge 3B <https://tektitebiz.com/product/charge-3b/>`__
     - 3
     - Yes
     - Charge cycles automatically with an extra resistor, sold separately.
       Supports USB-PD.
   * - `ToolkitRC Q4AC
       <https://www.helidirect.com/products/toolkitrc-q4ac-1-4s-100w-ac-200w-dc-4ch-smart-charger-xt60>`__
     - 4
     - Not for NiMH
     - Charge cycles. Built-in AC power supply. XT60 outputs need adapters for
       FTC batteries.
   * - `ToolkitRC M4Q
       <https://rcdrone.top/products/toolkitrc-m4q-charger?variant=43861588345056>`__
     - 4
     - Not for NiMH
     - Like the Q4AC, but available with XT30 outputs.

.. _battery guide charge cycling:

Charge cycling
--------------

*Charge cycling* is a maintenance procedure: fully charge the battery, slowly
discharge it to a safe voltage, and repeat for 2 to 5 cycles in a row. It can:

- break in new cells
- wake up batteries that sat on a shelf for months, or were repeatedly
  recharged after only light use
- break down crystals on the electrodes, which can improve internal resistance
- bring the pack's cells closer to the same level of charge

How to charge cycle a battery
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

#. **Charge** the battery fully at a moderate rate, typically 1.0A to 2.0A.
#. **Cool** it for up to 30 minutes, so heat doesn't stress the cells or skew
   readings.
#. **Discharge** it at a low and slow steady rate, typically 0.5A, until it
   reaches 10V (1V per cell). It's the low and slow discharge that helps the
   most for batteries. See the two methods below.
#. **Cool** it again to room temperature.
#. **Repeat** 1 or 2 more times, up to 5 cycles in total for a stubborn
   battery. Measure internal resistance each cycle, and stop when it no longer
   improves.

.. note::

   **Plan ahead:** discharging a full battery at 0.5A takes up to 6 hours, and
   charging at 1A takes at least 3 more. Several cycles may take days. If you
   discharge with a motor, check the voltage often, because nothing stops the
   battery from discharging past 10V. Better yet, write an FTC program to run
   the motor at full speed and monitor battery voltage, stopping when it reads
   10V or less.

There are two ways to discharge:

- **Smart charger:** Let it run the cycle automatically. A 10V stopping point
  is recommended.
- **Manually with a Motor:** Power one REV HD Hex, goBILDA Yellow Jacket or
  similar 550-class motor with its gearbox attached. A bare motor generally
  draws only 0.4A. Aim for 10V; going very slightly under is okay.

When to do it
^^^^^^^^^^^^^

Every cycle uses up part of the battery's life. Expect a total of 200 to 300
charge cycles in FTC, compared with 300 to 400 in other uses. So cycle a
battery only when there is a reason:

- it is brand new
- it is the start of the season, or the battery has gone unused for more than
  60 to 90 days
- it is sluggish after storage, has not been maintained properly, or shows high
  internal resistance

Otherwise, there is no reason to do it more than once per season. Some vendors
ask for more frequent cycling, even in storage; see :ref:`Appendix A <battery
guide vendor recommendations>`.

.. _battery guide measuring health:

Measuring battery health
------------------------

Internal resistance
^^^^^^^^^^^^^^^^^^^

As a battery ages, its :ref:`internal resistance <battery guide voltage sag>`
rises and the robot suffers more voltage sag. Tracking that rise is the best
way to judge a battery's decline and to plan its replacement.

.. warning::

   Don't try to measure internal resistance directly with a multimeter (a
   handheld electrical tester). This will likely permanently damage the meter.

Use one of these instead:

- a smart charger that measures it, such as the `Hitec RDX2 200
  <https://www.gobilda.com/hitec-rdx2-200-ac-dc-multi-function-smart-charger/>`__
- a dedicated tester, such as the `CTR Battery Beak
  <https://store.ctr-electronics.com/products/battery-beak>`__ or `goBILDA
  Battery Health Analyzer
  <https://www.gobilda.com/12v-battery-health-analyzer-nimh-3000mah/>`__

These devices are often *precise* but not *accurate*: they give about the same
reading each time, but it may not be the true value. Compare a battery with its
own earlier readings rather than relying on a single number.

**For advanced users:** You can `measure internal resistance manually
<https://www.instructables.com/How-to-measure-the-internal-resistance-of-a-batter/>`__
with a multimeter and `an extremely beefy resistor
<https://www.harfington.com/products/p-1350262>`__ that draws enough current
for an accurate measurement. Work very quickly, because the result changes as
the resistor heats up. Resistance in the meter's leads can also skew the
result, so use only equipment you trust.

.. _battery guide retiring:

When to retire a battery
^^^^^^^^^^^^^^^^^^^^^^^^

Compare each reading with the one you recorded when the battery was new. Once
internal resistance exceeds 150% of the starting value, the battery is probably
still considered "healthy" but no longer suitable for competition. From then
on, treat it as "practice only". For comparison:

.. list-table:: Internal resistance ratings
   :header-rows: 1
   :widths: 20 40

   * - Internal Resistance (mΩ)
     - Battery IR Rating
   * - 120 or less
     - Excellent
   * - 120 - 180
     - Good
   * - 180 - 240
     - Fair (might not use competitively)
   * - 240 or more
     - Questionable (absolutely not competitively)

Disposing of a battery
^^^^^^^^^^^^^^^^^^^^^^

Don't throw a NiMH battery in the trash. Tape over the connector and take it to
a battery recycling drop-off or household hazardous waste site. If a pack is
leaking, badly dented or has damaged wires, stop using it, don't charge it, and
bag it separately.

What wears a battery out
^^^^^^^^^^^^^^^^^^^^^^^^

Each charge and discharge slightly degrades the electrodes and reduces the
usable capacity. A battery wears out much faster if it is regularly:

- discharged too deeply
- charged quickly (and gets hot in the process)
- allowed to get too hot for too long during use or charging
- stored poorly, especially fully charged or overly drained

Following the vendor's charging and storage advice is the simplest way to keep
a battery competitive for longer.

.. _battery guide memory effect:

Memory effect
^^^^^^^^^^^^^

*Memory effect* is when a battery that is repeatedly recharged before it is
empty "learns" a smaller capacity, treating that partly used level as its new
empty point. It was a significant problem for NiCd batteries. NiMH is far less
affected, though older or heavily used cells can still show it. It is not a
major concern for most FTC teams, but it is a good reason to run an occasional
full discharge and charge instead of always topping off a partly used battery.

.. _battery guide season care:

Care through the season
-----------------------

When you get a new battery
^^^^^^^^^^^^^^^^^^^^^^^^^^

A new battery is a wonderful gift for a robot team. Do these steps in order
before you use it.

#. **Label your battery!** Use white gaffer's tape, or any tape that takes a
   thin marker well. Write your team number, so people at a competition know
   whom to return it to, and the year you bought it, so you can plan when to
   retire it. Leave space for internal resistance.
#. **Charge cycle it.** New batteries virtually always have high internal
   resistance, because they are fresh from the factory or have been in storage.
   Hydroxide layers and crystals may have built up on the electrodes, and the
   electrolyte may not have spread fully through the cells. :ref:`Charge
   cycling <battery guide charge cycling>` breaks down these barriers and
   brings the battery up to full performance.
#. **Measure internal resistance and write it on the label.** Do this *after*
   cycling, or the reading won't represent the battery. Every later check is
   compared with this number. See :ref:`Measuring battery health <battery guide
   measuring health>`.
#. **Consider replacing the connector.** If it is a Tamiya, especially on a
   Pitsco TETRIX MAX battery, replace it. An adapter is not enough, because the
   Tamiya itself is what overheats and deforms/fails. For other connectors this
   is a matter of preference. **Remove the fuse before you start.**

On competition days
^^^^^^^^^^^^^^^^^^^

NiMH batteries lose charge while sitting (*self-discharge*) faster than most
other rechargeable types. A full battery can lose a meaningful portion of its
charge within days to weeks, depending on temperature and age. One charged the
night before may perform noticeably worse than one charged that morning.

- Charge batteries as close to use as is reasonably possible.
- Top off any battery with a voltage less than 13V.
- Let batteries cool before charging, and stay with them while they charge.

At the start of each season
^^^^^^^^^^^^^^^^^^^^^^^^^^^

#. **Charge cycle the battery** to rejuvenate it after :ref:`storage <battery
   guide storage>`.
#. **Replace the fuse.** Competitive teams with high-performing robots should
   do this at the start of every season at a minimum, or more often, such as at
   the beginning of any high-level multi-day event. The next section explains
   why.
#. **Check that the label is still legible.**
#. **Inspect for damage** to the wires, casing, connector and fuse holder.
#. **Measure internal resistance** and compare it with the original. See
   :ref:`When to retire a battery <battery guide retiring>`.

Why fuses need replacing
^^^^^^^^^^^^^^^^^^^^^^^^

These batteries can easily deliver 30A. The `20A ATM fuse
<https://www.digikey.com/en/products/detail/littelfuse-inc/0297020.WXNV/146599>`__
(a small plug-in blade fuse) protects the robot's wiring by limiting that. But
a fuse doesn't "blow" the instant current passes 20A. It begins to heat up, and
how soon it blows depends on how far over its rating the current is.

.. list-table:: How a typical 20A fuse responds to too much current
   :header-rows: 1
   :stub-columns: 1
   :widths: 25 25 50

   * - Current
     - Percent of rating
     - What happens
   * - 22A
     - 110%
     - Will likely never blow
   * - 27A
     - 135%
     - Blows within 10 minutes
   * - 40A
     - 200%
     - Blows within 5 seconds
   * - Short circuit
     - Far above
     - Blows almost instantly

.. grid:: 1 1 1 1
   :gutter: 2

   .. grid-item-card::
      :class-header: sd-bg-dark font-weight-bold sd-text-white
      :class-body: sd-text-left body

      20A ATM Fuse

      ^^^

      .. figure:: images/20a_atm_fuse.jpg
         :align: center
         :alt: 20A ATM mini blade fuse
         :width: 50 %

      +++

      Littelfuse 20A ATM
   
Two things make a fuse blow sooner than expected:

- **Wear.** Damage from each overload adds up. A fuse weakened over a season
  may blow more easily at a Premier Event or the World Championship, when it
  matters most.
- **Heat.** Heat can lower the continuous rating of a fuse, allowing it to blow
  sooner.

Some fuse manufacturers also recommend not exceeding 80% of the rating of a
fuse to prevent nuisance blows due to natural manufacturing defects and general
wear on a fuse.

Fuses are cheap, so replace them before they become a problem.

.. _battery guide storage:

Storage
-------

Most batteries are damaged in the off-season, often without their owners
realizing it. Put batteries away properly at the end of each season.

#. **Charge or discharge to between 12.0V and 12.5V** (1.20V to 1.25V per
   cell), before storing for 30 to 90 days. Never store a battery fully charged
   for more than 2 to 4 weeks.
#. **Choose a cool, dry place,** ideally 50 to 68°F (10 to 20°C). Heat
   multiplies the chemical wear.
#. **Check every 1 to 3 months** and top back up to between 12.0V and 12.5V.
   NiMH cells lose roughly 1% of their charge per day at room temperature.
   Don't let the pack drop below 10V, or individual cells may drift below 1.0V
   (and certainly not below 0.9V) and suffer deep-discharge damage.
#. **Charge cycle the battery** before returning it to use. See :ref:`Charge
   cycling <battery guide charge cycling>`.

Why not store it full?
^^^^^^^^^^^^^^^^^^^^^^

A fully charged pack sits at about 14V (1.4V per cell) with high internal gas
pressure. Over months, this causes three kinds of damage:

- **It dries out.** The electrolyte breaks down faster, and venting permanently
  dries the cell.
- **Crystals grow.** Larger crystals form on the positive electrode and reduce
  its surface area. That raises internal resistance and lowers the voltage the
  battery can deliver under load.
- **The separator breaks down.** The nylon or polyolefin "sponge" between the
  electrodes degrades faster, which speeds up permanent voltage loss and raises
  the risk of tiny internal short circuits.

If "storing" the battery for between 2 and 4 weeks, it's likely fine to store
the battery fully charged, especially if it's going to be used in a battery
rotation.

.. _battery guide vendor recommendations:

Appendix A. Vendor recommendations
----------------------------------

Always follow the recommendations for your own battery. Where they differ from
the general advice in this guide, the vendor's take priority. All of these are
12V, 3000mAh packs, so 1C is 3A.

.. list-table:: Vendor charging recommendations
   :header-rows: 1
   :stub-columns: 1
   :widths: 27 26 23 15

   * - Battery
     - Charger
     - Charge rate
     - Lowest voltage
   * - `REV Robotics Slim, REV-31-1302
       <https://www.revrobotics.com/rev-31-1302/>`__
     - `REV-31-1299
       <https://www.revrobotics.com/12V-Slim-Battery-Accessories/>`__ (orange):
       0.9A or 1.8A
     - 1.8A to 2.0A recommended; at least 1.5A, at most 3.0A
     - 9.0V
   * - `AndyMark Flat Pack, am-5290
       <https://www.andymark.com/products/am-flat-pack-battery>`__
     - `am-5473
       <https://www.andymark.com/products/nimh-nicad-12v-ftc-battery-charger>`__:
       fixed 1.0A
     - Use the am-5473
     - Not stated
   * - `goBILDA Nested, 3100-0012-0020
       <https://www.gobilda.com/12v-nimh-nested-battery-3000mah-mh-fc-xt30-connector/>`__
     - `3101-0012-0001
       <https://www.gobilda.com/battery-charger-nicad-nimh-12-1/>`__: fixed
       1.0A
     - 1.0A recommended; up to 3.0A acceptable
     - 9.0V
   * - `Pitsco TETRIX MAX, 39057
       <https://www.pitsco.com/products/tetrix-12-volt-rechargeable-nimh-battery-pack>`__
     - `Global 41399
       <https://www.pitsco.com/products/global-nimh-battery-pack-charger>`__
       (black): 0.9A or 1.8A
     - 0.9A only
     - 8V (0.8V per cell)
   * - `Studica PP45 ARES, 70025
       <https://www.studica.com/12v-3000mah-nimh-battery-pack-pp45-ares>`__
     - `Studica 70026
       <https://www.studica.com/nimh-battery-pack-charger-pp45-ares>`__ (blue):
       0.9A or 1.8A
     - At most 1C (3A); must use the 70026
     - Not stated
   * - `Wattos WT-NMH1230
       <https://wattos.com.tr/urun/12v-3000mah-nimh-batarya/>`__
     - None sold
     - 1.0A
     - 10V (1.0V per cell); never below 8V (0.8V per cell)

Notes for each battery
^^^^^^^^^^^^^^^^^^^^^^

**REV Robotics.** On the REV-31-1299, use 1.8A; the 0.9A setting is not
recommended. It is reported that below 1.5A this charger can't correctly
measure the negative delta-V condition that tells it the battery is full. REV's
minimum rate makes it different from every other vendor. REV also says to let
the battery cool to room temperature both before and after charging.

**AndyMark.** The am-5473 is nearly identical to the goBILDA charger and
charges at the same rate. AndyMark gives no other charging or care advice.

**goBILDA and Matrix.** goBILDA publishes an extensive `user manual (PDF)
<https://www.gobilda.com/content/user_manuals/3100-0012-0020_user-manual.pdf>`__.
It notes that charging above 1.0A will degrade the battery over time. For
storage, it recommends 10V for 3 months or less, with a charge cycle every 3
months. For longer storage, use a slightly higher voltage so the battery
doesn't naturally drop below 9.0V. Charge cycle the battery (fully charge,
deplete, then fully charge) when it comes out of storage.

**Pitsco.** The 0.9A rate is printed on the battery, and Pitsco says to use
ONLY that rate even though its charger also offers 1.8A. One of the authors has
seen this charger get incredibly hot at 1.8A on occasion. That is a single data
point, but worth noting. Pitsco also says to charge cycle the battery once a
month, even in storage, and to replace it after two years of use.

**Studica.** Both charger settings appear to be safe, but Studica doesn't say
which is better for the battery. It says never to discharge at more than 10C
(30A). It gives no other care advice.

**Wattos.** Wattos recommends a continuous discharge of no more than 5C (15A),
and charging the battery at least once a month.

.. _battery guide glossary:

Appendix B. Glossary
--------------------

AWG (American Wire Gauge)
   A standard scale for wire thickness. A lower number means a thicker wire
   with less resistance, which can safely carry more current. The right size
   prevents voltage drop and overheating under motor loads.

Brownout
   A loss of power caused by voltage falling too low, which can restart the
   robot's electronics.

C-rate
   Current compared with capacity. For a 3000mAh battery, 1C is 3A.

Capacity (mAh)
   The total charge a battery can deliver.

Cell
   A single battery unit. An FTC pack has 10 cells of 1.2V each.

Charge cycling
   A maintenance procedure: fully charging a battery and slowly discharging it,
   several times in a row.

Current (A, amps)
   The flow rate of electricity. Motors draw more when under load or near
   stall, so wiring and batteries must handle the peaks without brownouts or
   overheating.

Cycle life
   How many full charge and discharge cycles a battery can undergo before its
   capacity drops significantly, often defined as 70% to 80% of the original.
   Frequent high-drain use, deep discharges and fast charging can shorten it,
   depending on the chemistry.

Electrode, electrolyte
   The two metal sheets inside a cell, and the liquid that lets them react.

Fuse
   A part that sacrifices itself to break the circuit when too much current
   flows, preventing damaged wiring, fires and component failure.

Internal resistance (IR)
   Resistance inside the battery that makes its voltage sag under high current.
   It rises with age or damage.

Memory effect
   Loss of usable capacity from repeatedly recharging before the battery is
   empty. Mostly seen in older NiCd batteries.

Negative delta-V
   The small dip in voltage that tells a charger a NiMH battery is full.

Nominal voltage
   The "nameplate" value, such as 12V. Actual voltage is higher when fully
   charged and can fall significantly lower under heavy load.

Power (W, watts)
   The rate at which electrical energy is turned into work: volts × amps. It
   determines how much mechanical output a motor can deliver, and helps you
   estimate your robot's total electrical demand.

Resistance (Ω, ohms)
   How strongly a material opposes current. It turns electrical energy into
   heat. On a robot, thin wires or poor connections can show up as slow motors
   or warm wiring.

Self-discharge
   Charge lost while a battery sits unused.

Thermal runaway
   A dangerous loop in which a battery heats faster than it can cool. It can
   lead to swelling, venting, smoke or fire, especially in damaged or
   improperly charged lithium batteries.

Voltage (V, volts)
   The electrical "pressure" that pushes current through a circuit. Higher
   voltage gives motors and controllers more potential power, affecting speed
   and responsiveness.

Voltage drop
   Voltage lost as electricity passes through wires, connectors and
   electronics. Too much leaves motors with less torque and speed, especially
   during sudden spikes in current.

Voltage sag
   The temporary fall in a battery's voltage under heavy load.
