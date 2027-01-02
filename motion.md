# Assembly motion

Independent checks on the exported nominal assembly. A sampled path is not a continuous clearance proof. Continuous checks use a verified containing section prism or rectangular envelope. The bound includes any material outside the initial envelope. Original clearance limit 1e-7 mm³; positive stop must exceed 0.01 mm³.

Wood and acrylic are absent from insertion steps where the original assembly procedure installs them afterwards. Parameter edits and static interference remain in the CAD scenario reports.

| Case | Backend | Result | Checks passed |
| --- | --- | --- | ---: |
| [acrylic_letter/side-assembly](acrylic_letter/side-assembly/README.md) | mitcad | passed | 41/41 |
| [acrylic_letter/side-assembly](acrylic_letter/side-assembly/README.md) | solidcraft | passed | 41/41 |
| [acrylic_letter/top-assembly](acrylic_letter/top-assembly/README.md) | mitcad | blocked | 0/0 |
| [acrylic_letter/top-assembly](acrylic_letter/top-assembly/README.md) | solidcraft | passed | 8/8 |
| [acrylic_letter/top-assembly-loft-pattern](acrylic_letter/top-assembly-loft-pattern/README.md) | mitcad | passed | 8/8 |
| [acrylic_letter/top-assembly-loft-pattern](acrylic_letter/top-assembly-loft-pattern/README.md) | solidcraft | passed | 8/8 |
| [acrylic_letter/vertical-assembly](acrylic_letter/vertical-assembly/README.md) | mitcad | passed | 67/67 |
| [acrylic_letter/vertical-assembly](acrylic_letter/vertical-assembly/README.md) | solidcraft | passed | 67/67 |

## acrylic_letter/side-assembly — mitcad

| Check | Volume (mm³) | Required | Result |
| --- | ---: | --- | --- |
| Right Jaw [0.0, 56, 0.0] against Base Frame | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 56, 0.0] against Wooden Slat | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 56, 0.0] against Acrylic Character | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 56, 0.0] against Left Jaw | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 48, 0.0] against Base Frame | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 48, 0.0] against Wooden Slat | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 48, 0.0] against Acrylic Character | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 48, 0.0] against Left Jaw | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 40, 0.0] against Base Frame | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 40, 0.0] against Wooden Slat | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 40, 0.0] against Acrylic Character | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 40, 0.0] against Left Jaw | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 32, 0.0] against Base Frame | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 32, 0.0] against Wooden Slat | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 32, 0.0] against Acrylic Character | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 32, 0.0] against Left Jaw | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 24, 0.0] against Base Frame | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 24, 0.0] against Wooden Slat | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 24, 0.0] against Acrylic Character | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 24, 0.0] against Left Jaw | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 16, 0.0] against Base Frame | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 16, 0.0] against Wooden Slat | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 16, 0.0] against Acrylic Character | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 16, 0.0] against Left Jaw | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 8, 0.0] against Base Frame | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 8, 0.0] against Wooden Slat | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 8, 0.0] against Acrylic Character | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 8, 0.0] against Left Jaw | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 1, 0.0] against Base Frame | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 1, 0.0] against Wooden Slat | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 1, 0.0] against Acrylic Character | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 1, 0.0] against Left Jaw | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 0, 0.0] against Base Frame | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 0, 0.0] against Wooden Slat | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 0, 0.0] against Acrylic Character | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 0, 0.0] against Left Jaw | 0 | <= 1e-07 | PASS |
| Right Jaw inside initial envelope | 0 | <= 1e-07 | PASS |
| Right Jaw continuous envelope against Base Frame | 0 | <= 1e-07 | PASS |
| Right Jaw continuous envelope against Wooden Slat | 0 | <= 1e-07 | PASS |
| Right Jaw continuous envelope against Acrylic Character | 0 | <= 1e-07 | PASS |
| Right Jaw continuous envelope against Left Jaw | 0 | <= 1e-07 | PASS |

## acrylic_letter/side-assembly — solidcraft

| Check | Volume (mm³) | Required | Result |
| --- | ---: | --- | --- |
| Right Jaw [0.0, 56, 0.0] against Base Frame | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 56, 0.0] against Wooden Slat | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 56, 0.0] against Acrylic Character | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 56, 0.0] against Left Jaw | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 48, 0.0] against Base Frame | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 48, 0.0] against Wooden Slat | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 48, 0.0] against Acrylic Character | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 48, 0.0] against Left Jaw | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 40, 0.0] against Base Frame | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 40, 0.0] against Wooden Slat | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 40, 0.0] against Acrylic Character | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 40, 0.0] against Left Jaw | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 32, 0.0] against Base Frame | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 32, 0.0] against Wooden Slat | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 32, 0.0] against Acrylic Character | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 32, 0.0] against Left Jaw | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 24, 0.0] against Base Frame | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 24, 0.0] against Wooden Slat | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 24, 0.0] against Acrylic Character | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 24, 0.0] against Left Jaw | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 16, 0.0] against Base Frame | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 16, 0.0] against Wooden Slat | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 16, 0.0] against Acrylic Character | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 16, 0.0] against Left Jaw | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 8, 0.0] against Base Frame | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 8, 0.0] against Wooden Slat | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 8, 0.0] against Acrylic Character | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 8, 0.0] against Left Jaw | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 1, 0.0] against Base Frame | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 1, 0.0] against Wooden Slat | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 1, 0.0] against Acrylic Character | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 1, 0.0] against Left Jaw | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 0, 0.0] against Base Frame | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 0, 0.0] against Wooden Slat | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 0, 0.0] against Acrylic Character | 0 | <= 1e-07 | PASS |
| Right Jaw [0.0, 0, 0.0] against Left Jaw | 0 | <= 1e-07 | PASS |
| Right Jaw inside initial envelope | 0 | <= 1e-07 | PASS |
| Right Jaw continuous envelope against Base Frame | 0 | <= 1e-07 | PASS |
| Right Jaw continuous envelope against Wooden Slat | 0 | <= 1e-07 | PASS |
| Right Jaw continuous envelope against Acrylic Character | 0 | <= 1e-07 | PASS |
| Right Jaw continuous envelope against Left Jaw | 0 | <= 1e-07 | PASS |

## acrylic_letter/top-assembly — mitcad

STEP export missing

| Check | Volume (mm³) | Required | Result |
| --- | ---: | --- | --- |

## acrylic_letter/top-assembly — solidcraft

| Check | Volume (mm³) | Required | Result |
| --- | ---: | --- | --- |
| Right Jaw [-10, 0.0, 0.0] against Base Frame | 0 | <= 1e-07 | PASS |
| Right Jaw [-8, 0.0, 0.0] against Base Frame | 0 | <= 1e-07 | PASS |
| Right Jaw [-6, 0.0, 0.0] against Base Frame | 0 | <= 1e-07 | PASS |
| Right Jaw [-4, 0.0, 0.0] against Base Frame | 0 | <= 1e-07 | PASS |
| Right Jaw [-2, 0.0, 0.0] against Base Frame | 0 | <= 1e-07 | PASS |
| Right Jaw [-1, 0.0, 0.0] against Base Frame | 0 | <= 1e-07 | PASS |
| Right Jaw [-0.5, 0.0, 0.0] against Base Frame | 0 | <= 1e-07 | PASS |
| Right Jaw [0, 0.0, 0.0] against Base Frame | 0 | <= 1e-07 | PASS |

## acrylic_letter/top-assembly-loft-pattern — mitcad

| Check | Volume (mm³) | Required | Result |
| --- | ---: | --- | --- |
| Right Jaw [-10, 0.0, 0.0] against Base Frame | 0 | <= 1e-07 | PASS |
| Right Jaw [-8, 0.0, 0.0] against Base Frame | 0 | <= 1e-07 | PASS |
| Right Jaw [-6, 0.0, 0.0] against Base Frame | 0 | <= 1e-07 | PASS |
| Right Jaw [-4, 0.0, 0.0] against Base Frame | 0 | <= 1e-07 | PASS |
| Right Jaw [-2, 0.0, 0.0] against Base Frame | 0 | <= 1e-07 | PASS |
| Right Jaw [-1, 0.0, 0.0] against Base Frame | 0 | <= 1e-07 | PASS |
| Right Jaw [-0.5, 0.0, 0.0] against Base Frame | 0 | <= 1e-07 | PASS |
| Right Jaw [0, 0.0, 0.0] against Base Frame | 0 | <= 1e-07 | PASS |

## acrylic_letter/top-assembly-loft-pattern — solidcraft

| Check | Volume (mm³) | Required | Result |
| --- | ---: | --- | --- |
| Right Jaw [-10, 0.0, 0.0] against Base Frame | 0 | <= 1e-07 | PASS |
| Right Jaw [-8, 0.0, 0.0] against Base Frame | 0 | <= 1e-07 | PASS |
| Right Jaw [-6, 0.0, 0.0] against Base Frame | 0 | <= 1e-07 | PASS |
| Right Jaw [-4, 0.0, 0.0] against Base Frame | 0 | <= 1e-07 | PASS |
| Right Jaw [-2, 0.0, 0.0] against Base Frame | 0 | <= 1e-07 | PASS |
| Right Jaw [-1, 0.0, 0.0] against Base Frame | 0 | <= 1e-07 | PASS |
| Right Jaw [-0.5, 0.0, 0.0] against Base Frame | 0 | <= 1e-07 | PASS |
| Right Jaw [0, 0.0, 0.0] against Base Frame | 0 | <= 1e-07 | PASS |

## acrylic_letter/vertical-assembly — mitcad

| Check | Volume (mm³) | Required | Result |
| --- | ---: | --- | --- |
| Right Jaw [-10.1, 0.0, 0.0] against Right Rail | 0 | <= 1e-07 | PASS |
| Right Jaw [-10.1, 0.0, 0.0] against Center Bridge | 0 | <= 1e-07 | PASS |
| Right Jaw [-10.1, 0.0, 0.0] against Left Rail | 0 | <= 1e-07 | PASS |
| Right Jaw [-10.1, 0.0, 0.0] against Left Jaw | 0 | <= 1e-07 | PASS |
| Right Jaw [-8, 0.0, 0.0] against Right Rail | 0 | <= 1e-07 | PASS |
| Right Jaw [-8, 0.0, 0.0] against Center Bridge | 0 | <= 1e-07 | PASS |
| Right Jaw [-8, 0.0, 0.0] against Left Rail | 0 | <= 1e-07 | PASS |
| Right Jaw [-8, 0.0, 0.0] against Left Jaw | 0 | <= 1e-07 | PASS |
| Right Jaw [-6, 0.0, 0.0] against Right Rail | 0 | <= 1e-07 | PASS |
| Right Jaw [-6, 0.0, 0.0] against Center Bridge | 0 | <= 1e-07 | PASS |
| Right Jaw [-6, 0.0, 0.0] against Left Rail | 0 | <= 1e-07 | PASS |
| Right Jaw [-6, 0.0, 0.0] against Left Jaw | 0 | <= 1e-07 | PASS |
| Right Jaw [-4, 0.0, 0.0] against Right Rail | 0 | <= 1e-07 | PASS |
| Right Jaw [-4, 0.0, 0.0] against Center Bridge | 0 | <= 1e-07 | PASS |
| Right Jaw [-4, 0.0, 0.0] against Left Rail | 0 | <= 1e-07 | PASS |
| Right Jaw [-4, 0.0, 0.0] against Left Jaw | 0 | <= 1e-07 | PASS |
| Right Jaw [-2, 0.0, 0.0] against Right Rail | 0 | <= 1e-07 | PASS |
| Right Jaw [-2, 0.0, 0.0] against Center Bridge | 0 | <= 1e-07 | PASS |
| Right Jaw [-2, 0.0, 0.0] against Left Rail | 0 | <= 1e-07 | PASS |
| Right Jaw [-2, 0.0, 0.0] against Left Jaw | 0 | <= 1e-07 | PASS |
| Right Jaw [-1, 0.0, 0.0] against Right Rail | 0 | <= 1e-07 | PASS |
| Right Jaw [-1, 0.0, 0.0] against Center Bridge | 0 | <= 1e-07 | PASS |
| Right Jaw [-1, 0.0, 0.0] against Left Rail | 0 | <= 1e-07 | PASS |
| Right Jaw [-1, 0.0, 0.0] against Left Jaw | 0 | <= 1e-07 | PASS |
| Right Jaw [-0.5, 0.0, 0.0] against Right Rail | 0 | <= 1e-07 | PASS |
| Right Jaw [-0.5, 0.0, 0.0] against Center Bridge | 0 | <= 1e-07 | PASS |
| Right Jaw [-0.5, 0.0, 0.0] against Left Rail | 0 | <= 1e-07 | PASS |
| Right Jaw [-0.5, 0.0, 0.0] against Left Jaw | 0 | <= 1e-07 | PASS |
| Right Jaw [-0.2, 0.0, 0.0] against Right Rail | 0 | <= 1e-07 | PASS |
| Right Jaw [-0.2, 0.0, 0.0] against Center Bridge | 0 | <= 1e-07 | PASS |
| Right Jaw [-0.2, 0.0, 0.0] against Left Rail | 0 | <= 1e-07 | PASS |
| Right Jaw [-0.2, 0.0, 0.0] against Left Jaw | 0 | <= 1e-07 | PASS |
| Right Jaw [0, 0.0, 0.0] against Right Rail | 0 | <= 1e-07 | PASS |
| Right Jaw [0, 0.0, 0.0] against Center Bridge | 0 | <= 1e-07 | PASS |
| Right Jaw [0, 0.0, 0.0] against Left Rail | 0 | <= 1e-07 | PASS |
| Right Jaw [0, 0.0, 0.0] against Left Jaw | 0 | <= 1e-07 | PASS |
| Center Bridge [0.0, 0.0, 10] against Right Rail | 0 | <= 1e-07 | PASS |
| Center Bridge [0.0, 0.0, 10] against Left Rail | 0 | <= 1e-07 | PASS |
| Center Bridge [0.0, 0.0, 6] against Right Rail | 0 | <= 1e-07 | PASS |
| Center Bridge [0.0, 0.0, 6] against Left Rail | 0 | <= 1e-07 | PASS |
| Center Bridge [0.0, 0.0, 3] against Right Rail | 0 | <= 1e-07 | PASS |
| Center Bridge [0.0, 0.0, 3] against Left Rail | 0 | <= 1e-07 | PASS |
| Center Bridge [0.0, 0.0, 1] against Right Rail | 0 | <= 1e-07 | PASS |
| Center Bridge [0.0, 0.0, 1] against Left Rail | 0 | <= 1e-07 | PASS |
| Center Bridge [0.0, 0.0, 0.5] against Right Rail | 0 | <= 1e-07 | PASS |
| Center Bridge [0.0, 0.0, 0.5] against Left Rail | 0 | <= 1e-07 | PASS |
| Center Bridge [0.0, 0.0, 0] against Right Rail | 0 | <= 1e-07 | PASS |
| Center Bridge [0.0, 0.0, 0] against Left Rail | 0 | <= 1e-07 | PASS |
| Center Bridge inside initial envelope | 0 | <= 1e-07 | PASS |
| Center Bridge continuous envelope against Right Rail | 0 | <= 1e-07 | PASS |
| Center Bridge continuous envelope against Left Rail | 0 | <= 1e-07 | PASS |
| Center Bridge continuous envelope against Wooden Slat | 0 | <= 1e-07 | PASS |
| Wooden Slat inside initial envelope | 0 | <= 1e-07 | PASS |
| Wooden Slat continuous envelope against Right Rail | 0 | <= 1e-07 | PASS |
| Wooden Slat continuous envelope against Left Rail | 0 | <= 1e-07 | PASS |
| Wooden Slat continuous envelope against Center Bridge | 0 | <= 1e-07 | PASS |
| Wooden Slat continuous envelope against Right Jaw | 0 | <= 1e-07 | PASS |
| Wooden Slat continuous envelope against Left Jaw | 0 | <= 1e-07 | PASS |
| Acrylic Character inside initial envelope | 0 | <= 1e-07 | PASS |
| Acrylic Character continuous envelope against Right Rail | 0 | <= 1e-07 | PASS |
| Acrylic Character continuous envelope against Left Rail | 0 | <= 1e-07 | PASS |
| Acrylic Character continuous envelope against Center Bridge | 0 | <= 1e-07 | PASS |
| Acrylic Character continuous envelope against Right Jaw | 0 | <= 1e-07 | PASS |
| Acrylic Character continuous envelope against Left Jaw | 0 | <= 1e-07 | PASS |
| Right Jaw restrained by Wooden Slat at (-0.5, 0, 0) | 40.4540747 | > 0.01 | PASS |
| Right Jaw restrained by Right Rail at (0.5, 0, 0) | 10.8535776 | > 0.01 | PASS |
| Right Jaw restrained by Right Rail at (0, 0, 1) | 32.1658097 | > 0.01 | PASS |

## acrylic_letter/vertical-assembly — solidcraft

| Check | Volume (mm³) | Required | Result |
| --- | ---: | --- | --- |
| Right Jaw [-10.1, 0.0, 0.0] against Right Rail | 0 | <= 1e-07 | PASS |
| Right Jaw [-10.1, 0.0, 0.0] against Center Bridge | 0 | <= 1e-07 | PASS |
| Right Jaw [-10.1, 0.0, 0.0] against Left Rail | 0 | <= 1e-07 | PASS |
| Right Jaw [-10.1, 0.0, 0.0] against Left Jaw | 0 | <= 1e-07 | PASS |
| Right Jaw [-8, 0.0, 0.0] against Right Rail | 0 | <= 1e-07 | PASS |
| Right Jaw [-8, 0.0, 0.0] against Center Bridge | 0 | <= 1e-07 | PASS |
| Right Jaw [-8, 0.0, 0.0] against Left Rail | 0 | <= 1e-07 | PASS |
| Right Jaw [-8, 0.0, 0.0] against Left Jaw | 0 | <= 1e-07 | PASS |
| Right Jaw [-6, 0.0, 0.0] against Right Rail | 0 | <= 1e-07 | PASS |
| Right Jaw [-6, 0.0, 0.0] against Center Bridge | 0 | <= 1e-07 | PASS |
| Right Jaw [-6, 0.0, 0.0] against Left Rail | 0 | <= 1e-07 | PASS |
| Right Jaw [-6, 0.0, 0.0] against Left Jaw | 0 | <= 1e-07 | PASS |
| Right Jaw [-4, 0.0, 0.0] against Right Rail | 0 | <= 1e-07 | PASS |
| Right Jaw [-4, 0.0, 0.0] against Center Bridge | 0 | <= 1e-07 | PASS |
| Right Jaw [-4, 0.0, 0.0] against Left Rail | 0 | <= 1e-07 | PASS |
| Right Jaw [-4, 0.0, 0.0] against Left Jaw | 0 | <= 1e-07 | PASS |
| Right Jaw [-2, 0.0, 0.0] against Right Rail | 0 | <= 1e-07 | PASS |
| Right Jaw [-2, 0.0, 0.0] against Center Bridge | 0 | <= 1e-07 | PASS |
| Right Jaw [-2, 0.0, 0.0] against Left Rail | 0 | <= 1e-07 | PASS |
| Right Jaw [-2, 0.0, 0.0] against Left Jaw | 0 | <= 1e-07 | PASS |
| Right Jaw [-1, 0.0, 0.0] against Right Rail | 0 | <= 1e-07 | PASS |
| Right Jaw [-1, 0.0, 0.0] against Center Bridge | 0 | <= 1e-07 | PASS |
| Right Jaw [-1, 0.0, 0.0] against Left Rail | 0 | <= 1e-07 | PASS |
| Right Jaw [-1, 0.0, 0.0] against Left Jaw | 0 | <= 1e-07 | PASS |
| Right Jaw [-0.5, 0.0, 0.0] against Right Rail | 0 | <= 1e-07 | PASS |
| Right Jaw [-0.5, 0.0, 0.0] against Center Bridge | 0 | <= 1e-07 | PASS |
| Right Jaw [-0.5, 0.0, 0.0] against Left Rail | 0 | <= 1e-07 | PASS |
| Right Jaw [-0.5, 0.0, 0.0] against Left Jaw | 0 | <= 1e-07 | PASS |
| Right Jaw [-0.2, 0.0, 0.0] against Right Rail | 0 | <= 1e-07 | PASS |
| Right Jaw [-0.2, 0.0, 0.0] against Center Bridge | 0 | <= 1e-07 | PASS |
| Right Jaw [-0.2, 0.0, 0.0] against Left Rail | 0 | <= 1e-07 | PASS |
| Right Jaw [-0.2, 0.0, 0.0] against Left Jaw | 0 | <= 1e-07 | PASS |
| Right Jaw [0, 0.0, 0.0] against Right Rail | 0 | <= 1e-07 | PASS |
| Right Jaw [0, 0.0, 0.0] against Center Bridge | 0 | <= 1e-07 | PASS |
| Right Jaw [0, 0.0, 0.0] against Left Rail | 0 | <= 1e-07 | PASS |
| Right Jaw [0, 0.0, 0.0] against Left Jaw | 0 | <= 1e-07 | PASS |
| Center Bridge [0.0, 0.0, 10] against Right Rail | 0 | <= 1e-07 | PASS |
| Center Bridge [0.0, 0.0, 10] against Left Rail | 0 | <= 1e-07 | PASS |
| Center Bridge [0.0, 0.0, 6] against Right Rail | 0 | <= 1e-07 | PASS |
| Center Bridge [0.0, 0.0, 6] against Left Rail | 0 | <= 1e-07 | PASS |
| Center Bridge [0.0, 0.0, 3] against Right Rail | 0 | <= 1e-07 | PASS |
| Center Bridge [0.0, 0.0, 3] against Left Rail | 0 | <= 1e-07 | PASS |
| Center Bridge [0.0, 0.0, 1] against Right Rail | 0 | <= 1e-07 | PASS |
| Center Bridge [0.0, 0.0, 1] against Left Rail | 0 | <= 1e-07 | PASS |
| Center Bridge [0.0, 0.0, 0.5] against Right Rail | 0 | <= 1e-07 | PASS |
| Center Bridge [0.0, 0.0, 0.5] against Left Rail | 0 | <= 1e-07 | PASS |
| Center Bridge [0.0, 0.0, 0] against Right Rail | 0 | <= 1e-07 | PASS |
| Center Bridge [0.0, 0.0, 0] against Left Rail | 0 | <= 1e-07 | PASS |
| Center Bridge inside initial envelope | 0 | <= 1e-07 | PASS |
| Center Bridge continuous envelope against Right Rail | 0 | <= 1e-07 | PASS |
| Center Bridge continuous envelope against Left Rail | 0 | <= 1e-07 | PASS |
| Center Bridge continuous envelope against Wooden Slat | 0 | <= 1e-07 | PASS |
| Wooden Slat inside initial envelope | 0 | <= 1e-07 | PASS |
| Wooden Slat continuous envelope against Right Rail | 0 | <= 1e-07 | PASS |
| Wooden Slat continuous envelope against Left Rail | 0 | <= 1e-07 | PASS |
| Wooden Slat continuous envelope against Center Bridge | 0 | <= 1e-07 | PASS |
| Wooden Slat continuous envelope against Right Jaw | 0 | <= 1e-07 | PASS |
| Wooden Slat continuous envelope against Left Jaw | 0 | <= 1e-07 | PASS |
| Acrylic Character inside initial envelope | 0 | <= 1e-07 | PASS |
| Acrylic Character continuous envelope against Right Rail | 0 | <= 1e-07 | PASS |
| Acrylic Character continuous envelope against Left Rail | 0 | <= 1e-07 | PASS |
| Acrylic Character continuous envelope against Center Bridge | 0 | <= 1e-07 | PASS |
| Acrylic Character continuous envelope against Right Jaw | 0 | <= 1e-07 | PASS |
| Acrylic Character continuous envelope against Left Jaw | 0 | <= 1e-07 | PASS |
| Right Jaw restrained by Wooden Slat at (-0.5, 0, 0) | 40.4540747 | > 0.01 | PASS |
| Right Jaw restrained by Right Rail at (0.5, 0, 0) | 10.853567 | > 0.01 | PASS |
| Right Jaw restrained by Right Rail at (0, 0, 1) | 32.1658112 | > 0.01 | PASS |
