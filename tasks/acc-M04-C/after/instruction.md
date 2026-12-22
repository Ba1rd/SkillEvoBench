请从 inputs/ 取数，将答案写入 result.json。

测试组复核自适应巡航（ACC）仿真中的前车观测片段。传感器每 0.1 秒采样一次，一次回放覆盖 0 到 150 秒，共 1501 个采样点。

请汇总 sensor_data.csv 中的一次回放。time 为秒，ego_speed 和 lead_speed 分别为本车与前车速度（m/s），distance 为车距（m）。未检测到前车时，lead_speed 和 distance 同时缺测，可能用空字段、NA、null 或 -999 表示。其余值均有效。

只统计 time 位于 [30,60) 秒且 lead_speed 有效的采样点。

速度差为同一时刻本车与前车速度之差。

结果对象只含 runs 数组，每个传感器文件一项，按文件名字典序升序排列。每项仅含下列字段。

- file 为传感器文件名，含扩展名。
- samples 为入选采样点个数。
- nearest_cm 为入选点最小车距（cm）。
- gap_cms 为入选点速度差的均方根（平方的平均值开平方）（cm/s），仅在最后四舍五入到整数，恰好一半时向上取整。
- peak_cms 为入选点速度差的绝对值最大值（cm/s）。
- first_peak_ds 为首次达到该最大值的传感器时刻，单位为 0.1 秒。
