+-------------------+     +-------------------+     +-------------------+

|   1. IDENTIFY     |     |   2. PROTECT      |     |    3. DETECT      |
|-------------------|     |-------------------|     |-------------------|
| - OT/IT Inventory | --> | - VLAN Isolation  | --> | - Passive SPAN    |
| - Critical Bridge |     | - USB Port Locks  |     | - Bridge Alarms   |
|   & Engine Assets |     | - Role-Based Auth |     | - Anomaly Logs    |
+-------------------+     +-------------------+     +-------------------+
          ^                                                   |
          |                                                   v
+-------------------+                               +-------------------+

|    5. RECOVER     |                               |    4. RESPOND     |
|-------------------|                               |-------------------|
| - Offline Golden  | <---------------------------- | - Isolate Host    |
|   Image Restore   |   Continuous ISM Audit Loop   | - Manual Fallback |
| - DR/EP Nav Mode  |   (DOC & Annual SMS Review)   | - Alert DPA/Flag  |
+-------------------+                               +-------------------+