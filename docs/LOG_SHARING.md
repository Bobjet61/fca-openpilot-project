# Sharing Evidence Without Sharing a Route

## Preferred workflow

1. Keep the original log local and encrypted.
2. Identify the smallest event window needed for analysis.
3. Extract only the signals necessary to test the hypothesis.
4. Replace absolute time with seconds from event start.
5. Replace routes and segments with neutral event labels.
6. Remove GPS, VIN, device identifiers, firmware serials, network data, and video.
7. Round values when exact precision is not required.
8. Review the export manually before posting.

## Minimum event table

For longitudinal work, a useful anonymized table may include:

- relative time;
- ego speed and acceleration;
- lead status, relative distance, relative velocity, probability, and source;
- planned acceleration and controller request;
- transmitted actuator request and acceptance/failure flags;
- driver gas/brake override as booleans;
- feature/mode state.

For lateral work, add desired/measured curvature, requested/applied torque, steering angle/rate, driver-override state, lane confidence, and EPS fault bits.

Do not include raw camera frames unless every identifiable detail has been reviewed and consented for publication.
