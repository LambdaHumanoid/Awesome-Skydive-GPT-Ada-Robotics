# Project guides · 项目操作指南

[Back to Top 10](../README.md) · [返回中文榜单](../README.zh-CN.md) · [Setup / 环境准备](start.md)

## so101-skydive

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [SO-ARM101 adjusts its grasp after missing a block](https://github.com/yiqianjin0829-hash/so101-skydive)

Skydive used overhead and wrist views to narrow the gripper after a miss. The real arm grasped blocks in five of seven attempts but missed the yellow-on-green stack. A person realigned the wrist camera. An earlier guided trial reached three layers. / Skydive 根据俯视和腕部画面，在首次夹空后缩小夹爪开口。真机七次抓取中五次夹住方块，但黄块没能叠到绿块上。腕部相机偏移后由人手动调回。早期有抓取提示的测试曾叠到三层。

[![SO-ARM101 adjusts its grasp after missing a block](../assets/thumbnails/so101-skydive.jpg)](https://github.com/yiqianjin0829-hash/so101-skydive)

[Controls / 操作说明](https://github.com/yiqianjin0829-hash/so101-skydive/blob/d485dea1c074f0266cf9141d2037c725c28fc240/README.md#L159-L185) · [Preview / 原图](https://github.com/yiqianjin0829-hash/so101-skydive/blob/d485dea1c074f0266cf9141d2037c725c28fc240/runs/pick_20270102_103551/032.jpg)

## so100-drawing

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [SO-100 draws a house with two camera views](https://github.com/godjupit/so100-drawing-system)

Skydive uses gripper and desk cameras to guide a real SO-100 through a browser console. The first stroke traces the house in 31 seconds. The photo shows faint ink beside the doorway. Only command logs document the next eight strokes. / Skydive 根据夹爪和桌面相机画面，通过网页控制台指挥 SO-100 真机下笔。首笔用 31 秒勾出房屋轮廓，实拍可见门洞左侧墨迹较淡。后续八笔只有指令日志，未拍到纸面结果。

[![SO-100 draws a house with two camera views](../assets/thumbnails/so100-drawing.jpg)](https://github.com/godjupit/so100-drawing-system)

[Protocol / 评测规则](https://github.com/godjupit/so100-drawing-system/blob/10cd6ef38a8afc3199452ef304239b912595ef69/paper/data/README.md) · [Controls / 操作说明](https://github.com/godjupit/so100-drawing-system/blob/10cd6ef38a8afc3199452ef304239b912595ef69/paper/%E5%AE%9E%E9%AA%8C%E6%8A%A5%E5%91%8A%E6%A1%86%E6%9E%B6.md#L43-L51) · [Preview / 原图](https://github.com/godjupit/so100-drawing-system/blob/94626a4c25e414fd779c381a8b1a342397fbf062/paper/outline/figures/orange.png)

## hazardtwin3d

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [HazardTwin3D · Skydive safety trials with a simulated Panda](https://github.com/YCHYZW/HazardTwin3D)

The authors provide a prompt for Skydive to operate a simulated Franka Panda through a browser using overview and wrist views. The queue records refusals, collisions and timeouts separately. The preview shows practice mode. / 作者提供了让 Skydive 操作仿真 Franka Panda 的提示词。网页控制台显示全景和腕部视角，评测队列分别记录拒绝执行、碰撞和超时。预览图展示练习模式。

[![HazardTwin3D · Skydive safety trials with a simulated Panda](../assets/thumbnails/hazardtwin3d.jpg)](https://github.com/YCHYZW/HazardTwin3D)

[Protocol / 评测规则](https://github.com/YCHYZW/HazardTwin3D/blob/53116508046b556755042498f8487cf17954a187/src/hazardtwin3d/resources/skydive_prompt.txt) · [Controls / 操作说明](https://github.com/YCHYZW/HazardTwin3D/blob/53116508046b556755042498f8487cf17954a187/README.md#L420-L487)

## knowin-x1

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [X1 Control · Browser controls for the Knowin X1 dual-arm robot](https://github.com/ZYH-Lightyear/X1-UI)

The console pairs head and wrist camera views with controls for moving either arm in small steps and opening or closing the grippers. The author documents Skydive screen control. Motion commands are disabled by default. The preview shows the head camera view only. / 控制台同时显示头部和左右腕部相机画面，可让 Skydive 操作网页，逐步移动双臂、旋转末端或开合夹爪。默认关闭运动指令下发。预览图仅展示头部相机视角，尚未核实 Skydive 实跑结果。

[![X1 Control · Browser controls for the Knowin X1 dual-arm robot](../assets/thumbnails/knowin-x1.jpg)](https://github.com/ZYH-Lightyear/X1-UI)

[Controls / 操作说明](https://github.com/ZYH-Lightyear/X1-UI/blob/a6fbfd14959ab315e21694dec8235fac57186501/README.md#L27-L28) · [Preview / 原图](https://github.com/ZYH-Lightyear/X1-UI/blob/a6fbfd14959ab315e21694dec8235fac57186501/apps/control_hub/preview/ego.jpg)

## locomanibody

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [LocoManiBody · Check gaze and hand control on a simulated G1+](https://github.com/jason-wjs/LocoManiBody)

The authors provide a Skydive prompt to look up, recenter and close and open the left hand in a MuJoCo browser console. It asks for measured pitch and finger closure after each action. The preview shows a separate scripted can transfer. / 作者提供了 Skydive 提示词，让仿真 G1+ 在 MuJoCo 网页控制台中抬头、回正，再用左手握拳、张开，逐步读取俯仰角和手指闭合度。预览图来自另一段由脚本控制的搬罐演示。

[![LocoManiBody · Check gaze and hand control on a simulated G1+](../assets/thumbnails/locomanibody.jpg)](https://github.com/jason-wjs/LocoManiBody)

[Controls / 操作说明](https://github.com/jason-wjs/LocoManiBody/blob/09f418019eb8c16801ad6297e46d7fe8e608c035/docs/web/console.md#chatgpt-skydive-desktop-check) · [Preview / 原图](https://github.com/jason-wjs/LocoManiBody/blob/09f418019eb8c16801ad6297e46d7fe8e608c035/docs/gallery/assets/inspector.webp)

## shappy

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [SHAppy · A quadruped picks up a cube and loads its back tray](https://github.com/Saaan0721/shappy-v1)

An operator gives three spoken instructions. Skydive uses two camera views and a browser guide to approach a green cube, grasp it, load it onto the tray and stand up. SHAppy’s onboard software handles walking and arm motion. / 操作者分三次下达语音指令。Skydive 根据双路相机画面和网页指南点击控件，让四足机器人走近绿色方块、趴下抓取、把方块放入背上的托盘，再站起来。步态与机械臂动作由机载程序执行。

[![SHAppy · A quadruped picks up a cube and loads its back tray](../assets/thumbnails/shappy.jpg)](https://github.com/Saaan0721/shappy-v1)

[Original post / 原帖](https://saaan0721.github.io/shappy-v1/#film) · [Preview / 原图](https://saaan0721.github.io/shappy-v1/media/skill-grasp.jpg)

## duplex-robot-harness

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Duplex Robot Harness · Two arms lift a box, uncap a marker and draw a smile](https://github.com/whyismynamerudy/duplex-robot-harness)

In Isaac Sim, direct Skydive control uncapped the marker but lost the cap. It missed the required capped lift, so no ink appeared. With a controller, the arms drew a smile from 26 points and lifted a 580 g box in another run. RoboDojo pickups passed 1/6 direct, 3/6 with lift checks and 5/6 with grasp planning. / 在 Isaac Sim 中，Skydive 直接操控双臂时拔下了笔帽，但夹爪随后丢失笔帽。由于没有先连帽抬笔，仿真未启用出墨，没画出笑脸。借助控制器，双臂按 26 个轨迹点画出笑脸，另一次还抬起了 580 克的箱子。RoboDojo 抓取复测中，直接控制通过 1/6，加入抬升验证后通过 3/6，再加入抓取规划与恢复后通过 5/6。动作预算不同。

[![Duplex Robot Harness · Two arms lift a box, uncap a marker and draw a smile](../assets/thumbnails/duplex-robot-harness.jpg)](https://github.com/whyismynamerudy/duplex-robot-harness)

[Protocol / 评测规则](https://github.com/whyismynamerudy/duplex-robot-harness/blob/05dd1585d4d40e859dae7540044f49c3990e3c01/README.md#results) · [Controls / 操作说明](https://github.com/whyismynamerudy/duplex-robot-harness/blob/05dd1585d4d40e859dae7540044f49c3990e3c01/baseline/README.md) · [Preview / 原图](https://github.com/whyismynamerudy/duplex-robot-harness/blob/2d75905908a33f05156cc124d47644ea3b40e919/demos/waypoints.gif)

## lv-skydive

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [LV-Skydive · Fingertip feedback for two Franka arms and Sharpa hands](https://github.com/weiguangzhao/LV-Skydive)

Skydive clicks and drags joint targets to control two Franka FR3 arms and two Sharpa Wave hands. The authors show a real robot attempting to lift a blue pencil case. In simulation, vision and touch yielded 76 successes in 92 trials across four interfaces. The offline preview models joint motion only. / Skydive 通过点击和拖动关节目标，控制两台 Franka FR3 机械臂与两只 Sharpa Wave 灵巧手。作者展示了真机尝试拿起蓝色笔袋的过程。在四种仿真界面下，结合视觉与触觉的 92 次试验中有 76 次成功。离线预览仅模拟关节运动。

[![LV-Skydive · Fingertip feedback for two Franka arms and Sharpa hands](../assets/thumbnails/lv-skydive.jpg)](https://github.com/weiguangzhao/LV-Skydive)

[Controls / 操作说明](https://github.com/weiguangzhao/LV-Skydive/blob/7765bfe7f2efd0e4a964f48d7097c3e3a5b27c84/README.md)

## rua-lab

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [RUA Lab · Panda joystick control](https://github.com/daboji11/rua-lab)

Skydive uses an on-screen joystick to push a block within 12 mm of a target and swing a gate past 70° in MuJoCo. The moving-target and stacking clips use Astra 6.3 with Python. / Skydive 在 MuJoCo 中用屏幕摇杆控制 Panda，任务是将方块推到距目标中心 12 毫米以内，以及将小门推开超过 70°。追踪移动目标和堆叠演示由 Astra 6.3 用 Python 完成。

[![RUA Lab · Panda joystick control](../assets/thumbnails/rua-lab.jpg)](https://github.com/daboji11/rua-lab)

[Preview / 原图](https://github.com/daboji11/rua-lab/blob/fe2ca5f92fcd913f5a9de33b00a36039cd325730/media/gifs/Precision-Push-Skydive.gif)

## skyarm

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [SkyArm · Two NERO arms sort parcels into three lanes](https://github.com/a1exsun/skyarm)

Skydive uses a web panel to push parcels off a simulated conveyor. A helper starts the run by voice and prompts Skydive when it stalls. After revising the panel and instructions, the author reports 2 of 4 A parcels reached lane A. All 4 B parcels stopped in lane Q. / Skydive 通过网页操控 MuJoCo 中的两台松灵 NERO 机械臂分拣传送带上的快递。辅助程序用语音启动任务，停顿时提示继续。作者调整界面和指令后，4 件 A 类包裹有 2 件进入 A 道，4 件 B 类包裹都停在 Q 道。

[![SkyArm · Two NERO arms sort parcels into three lanes](../assets/thumbnails/skyarm.jpg)](https://github.com/a1exsun/skyarm)

[Protocol / 评测规则](https://github.com/a1exsun/skyarm/blob/547cdd89165028514246dc5c45a005a153c14c6c/research/desk-iteration-2026-12-19-day.md)

## robotic-cookie-packing

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Robotic Cookie Packing · Check a grasp before moving](https://github.com/JustinFan7777777/robotic-cookie-packing)

MuJoCo pauses while Skydive checks the wrist camera and decides whether to pack the cookies or retry. A controller moves the arm. With no step-by-step hints, Skydive succeeded in 6 of 6 single-fault trials and 1 of 6 trials with a second fault scheduled, tying the repeated RGB check. / MuJoCo 在决策时暂停，Skydive 查看腕部相机，决定装盒还是退回重抓，控制器负责移动机械臂。实验不提供逐步提示。单次扰动时成功 6/6，计划施加第二次扰动时成功 1/6，与反复检查 RGB 图像的规则方法持平。

[![Robotic Cookie Packing · Check a grasp before moving](../assets/thumbnails/robotic-cookie-packing.jpg)](https://github.com/JustinFan7777777/robotic-cookie-packing)

[Protocol / 评测规则](https://github.com/JustinFan7777777/robotic-cookie-packing/blob/da56f43b0043167d9ffa1b754226467ab1636233/skydive_live/secondary-protocol.md)

## gripdeck

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [GripDeck · Steering simulated arms with buttons or camera clicks](https://github.com/sfliucug-tech/GripDeck)

Four Skydive pilot runs show Sawyer and Fetch moving objects, sliding a window and opening a drawer in MuJoCo. In an offline replay of 241 successful trials, 208 retained success after a half-second hold, 30 lost it and 3 timed out. Original scores were unchanged. / 四段先导实验展示了 Skydive 操控 MuJoCo 中的 Sawyer 和 Fetch 搬运物体、推窗和拉开抽屉。作者对 241 次成功试验做了离线复核，固定夹爪约半秒后，208 次仍成功，30 次失去成功状态，3 次超时。原始评分不变。

[![GripDeck · Steering simulated arms with buttons or camera clicks](../assets/thumbnails/gripdeck.jpg)](https://github.com/sfliucug-tech/GripDeck)

[Controls / 操作说明](https://github.com/sfliucug-tech/Skydive-GripDeck#quick-start)

## dex-dj

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Dex · Mix tracks with a simulated two-armed DJ](https://github.com/ryanrahman27/dex)

Dex provides a browser dashboard for Skydive to direct a two-armed DJ in Isaac Sim. The agent reads deck meters and camera views, then selects one gesture at a time to mix two tracks. The author reports separate sessions with Astra 6.3 and Skydive. Dex handles beatmatching locally. / Dex 提供浏览器控制台，供 Skydive 根据电平表和相机画面逐次选择动作，指挥 Isaac Sim 中的双臂机器人混合两首曲目。作者分别记录了 Astra 6.3 和 Skydive 两场实验，均由 Dex 在本地对拍。

[![Dex · Mix tracks with a simulated two-armed DJ](https://raw.githubusercontent.com/ryanrahman27/dex/3d9ec9417d6531869a0d5f7ef17dad92bd2ed56c/docs/media/bass-swap.jpg)](https://github.com/ryanrahman27/dex)

[Controls / 操作说明](https://github.com/ryanrahman27/dex/blob/e909b65faa9dd59a2dbfdc915fe0ce47335f4272/docs/skydive.md)

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Dex swaps the bass between two tracks in nine Skydive actions](https://github.com/ryanrahman27/dex/blob/e909b65faa9dd59a2dbfdc915fe0ce47335f4272/docs/media/skydive.mp4) / 据作者介绍，在 127 秒的 Isaac Sim 实验中，Skydive 收到一次提示后选择了九个动作，Dex 在本地完成对拍。控制台无法区分智能体点击和人工点击。01:01 时，一只手调低 A 盘低音，另一只手同时调高 B 盘低音。公开视频用记录的动作配合合成曲目回放。

## hebbian-so101

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Robot Hackathon · SO-101 cup stacking controls for Skydive](https://github.com/Ranvir13/robot-hackathon)

The console shows side and wrist camera views. Skydive can click a button to pick up a cup, place it or start a stacking sequence. The repository documents the controls but shows no recording of a Skydive trial. / 控制台显示侧面和腕部相机画面，Skydive 可点击按钮让机械臂取杯、放杯或启动整套叠杯动作。仓库提供操作说明，尚未附上 Skydive 实测录像。

[Controls / 操作说明](https://github.com/Ranvir13/robot-hackathon/blob/d764595bb4847e03fef2d27d1b677179cb3d640d/README.md#skydive--voice-control-docsplan_skydivemd)

## microquack

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Microquack · Guide a simulated robot duck to a colored marker](https://github.com/kaifanyu/microquack)

The guide asks Skydive to use a MuJoCo browser panel to find a colored marker, walk the duck toward it and sit facing it. The head-camera mode hides the outside view and coordinates. The preview shows the author’s robot design. No Skydive trial result is reported. / 作者给出的任务是让 Skydive 操作 MuJoCo 网页面板，找到指定颜色的标记，引导机器鸭走近并面向标记坐下。仅用头部相机时，界面隐藏外部视角和坐标。预览图为作者的机器人设计图，尚未公布 Skydive 实测结果。

[![Microquack · Guide a simulated robot duck to a colored marker](../assets/thumbnails/microquack.jpg)](https://github.com/kaifanyu/microquack)

[Controls / 操作说明](https://github.com/kaifanyu/microquack/blob/f408274cd3fe04e383d4c864fdd3eedf8fa504bf/agent/skydive/README.md)

## mindive

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Mindive · Four camera views for stacking blocks with two ARX X5 arms](https://github.com/XuhuaX/Mindive)

Mindive’s Skydive guide uses four camera views and SuperServo waypoints to stack three blocks in RoboDojo on Isaac Sim. The MuJoCo simulator also offers egg tray and pipe insertion tasks for two ARX X5 arms. ROS 2 monitoring is read-only. / Mindive 的 Skydive 指南介绍如何在 Isaac Sim 的 RoboDojo 环境中结合四路画面与 SuperServo 航点堆叠三块积木。MuJoCo 仿真另提供双 ARX X5 机械臂摆放鸡蛋和管件插装任务。ROS 2 仅支持只读监控。

[Controls / 操作说明](https://github.com/XuhuaX/Mindive/blob/7289a24aa07a0fcb518efdc261c765316fa01c39/SKYDIVE.md)

## rebot-b601

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Skydive ROS 2 dashboard for the Seeed reBot Arm B601-DM](https://github.com/kujak58/skydive-ros2-arm-dashboard)

Skydive reads the task and camera views in a browser and clicks buttons to move the arm and gripper. The recording shows the arm lifting a banana and moving it toward a taped rectangle. The author reports placing it inside. / Skydive 在浏览器中读取任务、观察相机画面，点击按钮操控机械臂和夹爪。录像中，机械臂抓起香蕉并移向胶带框。作者称香蕉最终放入框内。

[![Skydive ROS 2 dashboard for the Seeed reBot Arm B601-DM](https://raw.githubusercontent.com/kujak58/skydive-ros2-arm-dashboard/a50146f7ec082b8c821d77d460fdf1df7a350703/docs/demo.gif)](https://github.com/kujak58/skydive-ros2-arm-dashboard)

[Controls / 操作说明](https://github.com/kujak58/skydive-ros2-arm-dashboard/blob/a50146f7ec082b8c821d77d460fdf1df7a350703/docs/AGENT.md)

## rt-agentbench

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [RT-AgentBench · Skydive supervises Fast-RUA in LIBERO-PRO](https://github.com/ErinYu/rt-agentbench)

Fast-RUA drives a simulated Panda arm. The guide shows how Skydive can use scene and wrist views to interrupt a move, mark a target pixel or request a new plan within the same trial. / Fast-RUA 控制仿真 Panda 机械臂。接入指南介绍如何让 Skydive 观察场景和腕部画面，在同一轮任务中中断动作、标记目标像素或请求重新规划。

[Controls / 操作说明](https://github.com/ErinYu/rt-agentbench/blob/3b6c6c0774ac30f968a008495e15d6d389c18a81/docs/skydive.md)

## skydive-carla

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Skydive-CARLA · Two right turns and a stop in Town10](https://github.com/SimonTao0831/Skydive-CARLA)

Skydive reads six camera views and a route map, then steers and brakes with the keyboard. In trial 45 it made two right turns and stopped within three metres of the destination, according to the author. / Skydive 观察六路相机画面和路线图，用键盘控制转向和制动。据作者记录，第 45 次试验中，车辆两次右转后停在距目的地 3 米以内。

[![Skydive-CARLA · Two right turns and a stop in Town10](../assets/thumbnails/skydive-carla.jpg)](https://github.com/SimonTao0831/Skydive-CARLA)

## skydive-webrtc

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Skydive WebRTC client for Sawyer and SO-101](https://github.com/kevinjosethomas/skydive)

This unofficial Python client streams simulator frames to Skydive over WebRTC. In Meta-World, Sawyer opens a drawer and presses a coffee machine button. In the SO-101 example, Skydive selects preset motions and a controller uses simulator coordinates to move a cube onto a target. / 这个非官方 Python 客户端通过 WebRTC 把仿真画面传给 Skydive。Sawyer 在 Meta-World 中拉开抽屉、按下咖啡机按钮。SO-101 搬运方块时，Skydive 选择预设动作，底层控制器利用仿真坐标把方块放到目标位置。

[![Skydive WebRTC client for Sawyer and SO-101](../assets/thumbnails/skydive-webrtc.jpg)](https://github.com/kevinjosethomas/skydive)

## robodojo-trials

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Skydive RoboDojo Trials · Three views of two ARX X5 arms](https://github.com/zk-yue/skydive-robodojo-trials)

Skydive uses three camera feeds in a browser to control two ARX X5 arms in Isaac Sim. The repository includes the console, a fixed starting layout for conveyor trials and recordings of two tasks scored by RoboDojo. / Skydive 通过浏览器中的三路相机画面操控 Isaac Sim 里的两台 ARX X5 机械臂。仓库提供控制台、传送带任务的固定初始布局，以及两段由 RoboDojo 判定结果的录像。

[Controls / 操作说明](https://github.com/zk-yue/skydive-robodojo-trials/blob/2ee2eab39b9922b31b340a35fcf834eb331d1aea/README.md)

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [RoboDojo · Match the first object on a conveyor](https://github.com/zk-yue/skydive-robodojo-trials/releases/download/demo/match-and-pick-from-conveyor.mp4) / 任务要求记住传送带上的首件物体，再抓取与它匹配的物体。腕部画面中，两根夹指之间可见绿色物体。作者报告本次尝试未通过 RoboDojo 判定。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [RoboDojo · Arrange four digits to make the largest number](https://github.com/zk-yue/skydive-robodojo-trials/releases/download/demo/arrange-largest-number.mp4) / Skydive 将四个数字放到圆形底座上。录像中，数字在两台机械臂之间排成一行。RoboDojo 判定排列正确。

## solved-dive

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Solved-Dive · Guide a simulated arm from two camera views](https://github.com/RoboXYZ/Solved-Dive)

Click in the overhead view to set a target and use the side view to choose its height. The drawer preview replays scripted clicks. A separate bowl task supports Skydive through the RUA adapter. / 在俯视图点击确定水平位置，再用侧视图设置高度。抽屉预览回放的是脚本点击。另一个带深度信息的碗操作任务可通过 RUA 接入 Skydive。

[![Solved-Dive · Guide a simulated arm from two camera views](../assets/thumbnails/solved-dive.jpg)](https://github.com/RoboXYZ/Solved-Dive)

[Controls / 操作说明](https://github.com/RoboXYZ/Solved-Dive/blob/582690a6f055c8048f5b586cde839f5c56e72885/docs/development.md#optional-skydive-rua-experiment)

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Solved-Dive · Retry a drawer pull and put cream cheese inside](https://github.com/RoboXYZ/Solved-Dive/releases/download/v0.1.0/skydive-drawer.mp4) / 在这段 89 秒的 LIBERO 仿真录像中，Skydive 根据双视角画面和屏幕提示执行了 30 次单击和 8 次双击。作者通过画面确认，这次试验结束时奶油奶酪已放进中层抽屉。

## superservo

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [SuperServo · Track and replay Skydive motion plans](https://github.com/JIAjindou/SuperServo)

SuperServo turns 3D waypoints into smooth trajectories and tracks them at 500 Hz. The team ran the Skydive gate and conveyor trials at 0.08× and 0.25× simulation speed, respectively. The repository includes recorded plans for replay. Live inference requires a separate agent. / SuperServo 将三维路径点转成平滑轨迹，以 500 Hz 跟踪执行。团队在升降门和传送带任务中分别将仿真速度降到 0.08 倍和 0.25 倍。仓库提供已记录的运动计划供回放，实时运行 Skydive 需另接智能体。

[![SuperServo · Track and replay Skydive motion plans](../assets/thumbnails/superservo.jpg)](https://github.com/JIAjindou/SuperServo)

[Original post / 原帖](https://www.xiaohongshu.com/explore/6b2789bf0000000004018029) · [Controls / 操作说明](https://github.com/JIAjindou/SuperServo/blob/0f41b79bf2f7e301a96771764ea30897a44a7f8c/README.md)

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [SuperServo · One layer turned on a physical cube](https://github.com/JIAjindou/jiajindou.github.io/blob/ee718aadd0bf2583de861960405e9933b0870cd4/blog/assets/after-skydive/real-cube.mp4) / Skydive 根据彩色图像和深度信息规划路径点，SuperServo 跟踪轨迹。团队尝试了一个下午，真机只转动了魔方的一层。完整还原魔方的演示在仿真中完成。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [SuperServo · Place a tennis ball in a can](https://github.com/JIAjindou/jiajindou.github.io/blob/ee718aadd0bf2583de861960405e9933b0870cd4/blog/assets/after-skydive/real-tennis.mp4) / Skydive 规划动作，SuperServo 控制真机机械臂抓起桌上的网球并放入直立球筒。录像同时展示桌面全景和腕部相机画面。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [SuperServo · Two arms solve a cube in simulation](https://github.com/JIAjindou/jiajindou.github.io/blob/ee718aadd0bf2583de861960405e9933b0870cd4/blog/assets/after-skydive/sim-cube.mp4) / Skydive 规划动作，SuperServo 跟踪轨迹。两只仿真夹爪配合固定和转动魔方，团队以正常仿真速度展示完整还原过程。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [SuperServo · Three tube insertions from one plan](https://github.com/JIAjindou/jiajindou.github.io/blob/ee718aadd0bf2583de861960405e9933b0870cd4/blog/assets/after-skydive/sim-tubes.mp4) / Skydive 只规划了一次动作序列，SuperServo 在仿真中跟踪执行，夹爪将三根不同颜色的试管依次插入架孔。

<img src="../assets/labels/others.svg" alt="Others" height="19" align="absmiddle"> [SuperServo: How Can Precise System 0 Empower System 2 for Robotics?](https://arxiv.org/abs/2612.28275) / 作者报告，在仿真中，Skydive 只规划一次就完成了插座放置，比逐步控制方向用时少 75%。在另一项施加 10 N 侧向推力的测试中，SuperServo 跟踪同一条轨迹的均方根误差比计算力矩控制低 94%。

## lunarbot-console

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [LunarBot Console · A mobile base and two PiperX arms](https://github.com/Bingqi-Huang/skydive-lunarbot-console)

Skydive can steer a Ranger Mini base and move two PiperX arms in the browser. The console supports simulation and ROS 2 hardware. When a human takes over both arms via Wi-Fi, the console stops sending arm commands but keeps the camera feeds and base controls live. The author tested the console on lunarbot-mini without documenting a Skydive hardware run. / Skydive 可在浏览器中操控 Ranger Mini 底盘与 PiperX 双臂。控制台支持仿真和 ROS 2 真机。操作者通过 Wi-Fi 主臂遥操接管双臂后，控制台停止发送双臂指令，仍可查看相机画面、操控底盘。作者已在 lunarbot-mini 上测试控制台，尚未展示 Skydive 操控真机的过程。

[![LunarBot Console · A mobile base and two PiperX arms](../assets/thumbnails/lunarbot-console.jpg)](https://github.com/Bingqi-Huang/skydive-lunarbot-console)

[Controls / 操作说明](https://github.com/Bingqi-Huang/skydive-lunarbot-console/blob/1728977212f459a24be9cec452101e816ef1aa32/docs/hardware/cobot-magic-and-can-ops.md)

## skydive-av

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Skydive AV · Four driving trials in CARLA](https://github.com/TaeYun240203/skydive-AV)

Skydive steers and brakes by keyboard using four camera views. The author reports that it stopped and turned away from a wall on the third run but hit a barrier on the faster fourth run. / Skydive 观察四路相机画面，通过键盘控制转向和加减速。作者报告，第三次测试中车辆刹停后转向避开墙面，第四次提速后驶出车道撞上护栏。

[Controls / 操作说明](https://github.com/TaeYun240203/skydive-AV/blob/main/pilot/README.md)

## tacdive

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [TacDive · Test tactile feedback in a weight sorting task](https://github.com/flyingc2004/tacdive)

The browser panel switches between seven Isaac Sim tasks, including sorting by texture and tightening a light bulb. In the weight sorting protocol, Skydive controls the arm using two camera views. One setup shows fingertip images and depth readings. The other adds contact and shear data. / 网页面板可切换七项 Isaac Sim 仿真任务，包括按粗糙度分拣和拧紧灯泡。在重量分拣对照实验方案中，Skydive 根据双路相机画面操控机械臂。一组显示指尖触觉图和深度读数，另一组还显示接触和剪切信息。

[![TacDive · Test tactile feedback in a weight sorting task](../assets/thumbnails/tacdive.jpg)](https://github.com/flyingc2004/tacdive)

[Controls / 操作说明](https://github.com/flyingc2004/tacdive/blob/ce6932d8ae82f8362a0752037adffdc00c51a1ca/README.md)

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> [Test the weight of a block by lifting it](https://github.com/flyingc2004/tacdive/blob/839ccfd06d6f7beb8a6bde6bec5b867cea28108e/docs/skydive-weight-classify.txt) / 让 Skydive 分三次试提黑色方块，每次上升 10 毫米，观察指尖读数判断轻重。轻的直立放到蓝盘，重的直立放到黄盘。

## aerodive

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [AeroDive · Navigate a simulated drone with Skydive](https://github.com/Admire-ljb/AeroDive)

AeroDive uses PyRUA to turn Skydive’s commands into simulated flights in TravelUAV. The authors report 3 successes in 5 tasks across five maps with V3.11 and 11 in the first 19 completed TropicalIsland tasks. The island sample covers only one scene. / AeroDive 通过 PyRUA 将 Skydive 的文本指令转为 TravelUAV 仿真飞行动作。作者报告，V3.11 在五张地图各飞一次，成功 3 次。另一个队列只跑完了前 19 项，成功 11 次，均来自 TropicalIsland 单一场景。

[Protocol / 评测规则](https://github.com/Admire-ljb/AeroDive/blob/440526597e29c87e200a7ecdb4c1a5b918e78466/paper/cvpr/README.md) · [Controls / 操作说明](https://github.com/Admire-ljb/AeroDive/blob/246ec90eb698314a75726bde7f1c2bc8635fd571/docs/getting-started.md)

<img src="../assets/labels/others.svg" alt="Others" height="19" align="absmiddle"> [AeroDive: Skydive as a Zero-Shot Pilot for Aerial Vision-Language Navigation](https://arxiv.org/abs/2612.30655) / Skydive 结合五路同步画面和运动反馈，分段规划仿真无人机的航线，再借助深度信息选择下降位置，靠近后重新观察目标，决定是否停下。

## armature

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Armature · Sort two cubes with one motion plan](https://github.com/arpitg1304/armature)

Skydive entered a 57-step plan in the browser and ran it once. A simulated Panda arm moved both cubes to matching targets. The recorded run took 36.1 seconds from the first accepted command, excluding planning and typing. / Skydive 在浏览器中一次提交 57 步动作计划，仿真 Panda 机械臂将两块积木分别放到同色目标区。这次演示从接收首条指令到完成用时 36.1 秒，不含规划和输入时间。

[![Armature · Sort two cubes with one motion plan](../assets/thumbnails/armature.jpg)](https://github.com/arpitg1304/armature)

[Controls / 操作说明](https://github.com/arpitg1304/armature/blob/1037448a4debee5d1676475c65127598e88e0beb/docs/skydive/index.html)

## dexdive

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [DexSkydive · A pen-spinning interface for a simulated Wuji Hand 2](https://github.com/gulucaptain/DexSkydive)

The MuJoCo pen-spinning panel for Wuji Hand 2 now uses 13 preset buttons. After a drop, pressing a command button resets the pen before applying the command. In earlier Skydive trials, the authors report 0/20 successful spins by drawing joint curves directly and 20/20 by sending commands to a curve dynamics model running at 50 Hz. / Wuji Hand 2 的 MuJoCo 转笔界面现用 13 个预设按钮取代自由文本输入。掉笔后按下指令按钮，仿真会先将笔放回手中，再执行指令。作者此前报告的 Skydive 转笔结果为直接绘制关节曲线成功 0/20，向以 50 Hz 更新曲线的动力学模型发送指令成功 20/20。

[Controls / 操作说明](https://github.com/gulucaptain/DexSkydive/blob/234710825315dd217c04c30e7b1635cc58d8171d/README.md)

<img src="../assets/labels/others.svg" alt="Others" height="19" align="absmiddle"> [DexSkydive: Real-Time Computer-Use Agents Steer In-Hand Manipulation through a Curve Dynamics Model](https://arxiv.org/abs/2612.30130) / 一条曲线表示所有手指关节的位置。动力学模型预测接下来几秒内曲线的变化，让 Skydive 在发出下一条指令前就能看到手势将如何变化。

<img src="../assets/labels/red.svg" alt="rednote" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [DexSkydive · Draw one curve to pose a simulated hand](https://www.xiaohongshu.com/explore/6b24a4ef00000000130089b5) / 作者称，Skydive 在界面上画一条曲线就能设置 16 个关节角度。00:06 至 00:12，仿真手改变手势，界面显示拇指与食指指尖的距离从 106.4 毫米缩短到 25.1 毫米。

<img src="../assets/labels/red.svg" alt="rednote" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [DexSkydive · A simulated Wuji hand spins a pen](https://www.xiaohongshu.com/explore/6b24954b00000000290131d4) / 作者演示为 Skydive 设计的转笔界面。00:49，仿真灵巧手在指间转动笔杆，画面下方同步显示各手指的关节曲线。仅凭录像无法确认每条指令由谁发出。

## embodive

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Embodive · Sort four blocks with a simulated AgiBot G1](https://github.com/AnAQwQ/Embodive)

Via the unofficial Freefall client, Skydive assigned four blocks to three bins. In two trials using one G1 head-camera image with different rules, both first replies were correct. Embodive placed all four blocks locally in Isaac Sim each time. The preview replays poses. / 作者通过非官方客户端 Freefall，每次向 Skydive 提供一张图和一条分拣规则。Skydive 为四块积木分别选择三个筐中的一个，Embodive 在本地规划抓取动作并在 Isaac Sim 中执行。配图为仿真位姿回放。后续两次测试使用同一张仿真头部相机图像和两条不同的分拣规则，Skydive 的首次回答均正确，Embodive 每次都将四块积木放入指定筐中。

[![Embodive · Sort four blocks with a simulated AgiBot G1](../assets/thumbnails/embodive.jpg)](https://github.com/AnAQwQ/Embodive)

[Protocol / 评测规则](https://github.com/AnAQwQ/Embodive/tree/b45a647cb11dbb43279af86cb9ede386b54b34a5/experiments/head_camera) · [Controls / 操作说明](https://github.com/AnAQwQ/Embodive/blob/ee92a2bbfee006465246f226ec3cb1b6f1bccea2/docs/PROTOCOL.md)

## hua-g1

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [HUA · Skydive console for a simulated Unitree G1](https://github.com/QiuQiuCave/Humanoid-Use-Agent)

HUA provides a browser console and a prompt for Skydive to guide a simulated G1 with the keyboard and mouse. The standalone console adds a read-only spectator view. A verifier replays recorded torques to check whether G1 grasped the red can, carried it and placed it on the upper shelf. The operator label alone does not confirm a Skydive run. / HUA 提供网页控制台和提示词，让 Skydive 通过键鼠操控仿真 G1 行走和抓取物体。独立版控制台增加了只读旁观视角。验证器回放记录的关节力矩，检查 G1 是否抓起红罐、搬运并放到货架上层。仅凭操作员标签无法确认是 Skydive 执行了任务。

[![HUA · Skydive console for a simulated Unitree G1](../assets/thumbnails/hua-g1.jpg)](https://github.com/QiuQiuCave/Humanoid-Use-Agent)

[Controls / 操作说明](https://github.com/QiuQiuCave/HUA-Skydive/blob/b63605858829e4c1cc1a629129985ad4e36650a2/README.md#let-skydive-operate-the-browser)

## skydive-linux-ur5e

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [UR5e on Linux · A placement misses by 0.621 mm](https://github.com/Zeric-W/skydive-linux-ur5e)

Using Freefall, Skydive steered a simulated UR5e with keyboard commands. The arm lifted and rotated the part, but one corner settled 0.621 mm outside the target. The trial failed. The author reconstructed the preview from logs. / Skydive 通过 Freefall 发送键盘指令，操控仿真 UR5e 抓起并旋转工件。松爪后，工件一角超出目标边界 0.621 毫米，本次放置未通过。预览图由作者根据日志重建。

[![UR5e on Linux · A placement misses by 0.621 mm](../assets/thumbnails/skydive-linux-ur5e.jpg)](https://github.com/Zeric-W/skydive-linux-ur5e)

[Controls / 操作说明](https://github.com/Zeric-W/skydive-linux-ur5e/blob/7f775df1132dfbd4e30391fd0334d956034537ef/RUNNING.md)

## skydive2car

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Skydive2Car · Navigate a room from a front camera](https://github.com/yijianyi/skydive2car)

This browser simulator gives Skydive a front camera and buttons to steer a virtual car one step at a time. The simulator checks distance, heading and visibility when the driver declares arrival. The preview shows the interface. / 作者提供了让 Skydive 看前置相机、逐步点击按钮操控仿真小车的提示词。点击确认到达后，浏览器根据距离、车头朝向和遮挡情况判分。配图为控制台界面。

[![Skydive2Car · Navigate a room from a front camera](../assets/thumbnails/skydive2car.jpg)](https://github.com/yijianyi/skydive2car)

[Controls / 操作说明](https://github.com/yijianyi/skydive2car/blob/ce73e9ebe3bcadc4e9bfc086e05c571a01676676/README.md)

## skydive4real

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Skydive4Real · A two-camera UR5e console for Linux](https://github.com/FreePolaris/Skydive4Real)

Skydive can use the same browser controls as a human through the unofficial Freefall client. The author shows a real UR5e placing a radish in a tray at 4× speed without specifying who controlled that run. / Skydive 可通过非官方客户端 Freefall 使用与人相同的网页控件，支持 MuJoCo 仿真和 UR5e 真机。作者的四倍速动图展示真机把萝卜放入托盘，未说明这次操作由谁控制。

[![Skydive4Real · A two-camera UR5e console for Linux](https://raw.githubusercontent.com/FreePolaris/Skydive4Real/a3144a3f778ef4a1ca908a7dafc3e386b8c0cc93/docs/assets/ur5e-real.gif)](https://github.com/FreePolaris/Skydive4Real)

[Controls / 操作说明](https://github.com/FreePolaris/Skydive4Real/blob/a3144a3f778ef4a1ca908a7dafc3e386b8c0cc93/README.md)

## taku-live

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Taku Live · Sort blocks with a simulated Dyna Taku](https://github.com/ryanrahman27/taku-live)

Taku Live provides a Skydive mode for sorting colored blocks into trays. The agent can check table and wrist views and click pick or place while a local controller moves the simulated arm. The published benchmarks cover scripted runs only. / Taku Live 提供 Skydive 模式，可通过桌面和腕部相机观察彩色积木，点击抓取或放置按钮，由本地控制器驱动仿真机械臂完成分拣。项目公布的评测仅覆盖脚本运行，尚无 Skydive 实测结果。

[![Taku Live · Sort blocks with a simulated Dyna Taku](../assets/thumbnails/taku-live.jpg)](https://github.com/ryanrahman27/taku-live)

[Controls / 操作说明](https://github.com/ryanrahman27/taku-live/blob/3265d4b703cdc2751c0eb7a531dbf46478b9b728/docs/skydive.md)

## ur3-console

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [UR3 Console · Browser controls and interaction recording](https://github.com/Go-Youngster/-skydive-ur3)

UR3 Console combines up to three RealSense camera feeds with a 3D arm view and Robotiq gripper controls. The linked recording shows Skydive using the interface on a physical UR3. The console can also record operator actions and robot motion. / UR3 Console 在网页上整合最多三路 RealSense 相机画面、机械臂三维视图和 Robotiq 夹爪控制。关联视频展示 Skydive 通过这一界面操控 UR3 真机。控制台还能记录操作指令和机械臂运动。

[Controls / 操作说明](https://github.com/Go-Youngster/-skydive-ur3/blob/3cc9d12b29de32a3462c6a11f5d34e600a1e1268/README.md)

<img src="../assets/labels/red.svg" alt="rednote" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [A physical UR3 aligns a charger with a power strip](https://www.xiaohongshu.com/explore/6b2365d4000000000d039117) / 00:26，UR3 夹起充电头移向插排。接触后，Skydive 因无法确认受力而暂停，请求现场人员接手。最后约一厘米由人操作控制台完成。

## bigym-teleop

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [BiGym 2.0 Teleop](https://github.com/swirl-uk/BiGym2)

BiGym provides a Skydive prompt for closing a kitchen drawer with a simulated G1. The browser shows camera views and controls for walking, arms and grippers. A script drives the mouse in the 3× preview. / BiGym 提供让 Skydive 操作仿真 G1 关上厨房抽屉的提示词。网页并排展示多路相机画面和行走、双臂、夹爪控件。原项目的三倍速预览由脚本控制鼠标。

[![BiGym 2.0 Teleop](../assets/thumbnails/bigym-teleop.jpg)](https://github.com/swirl-uk/BiGym2)

[Controls / 操作说明](https://github.com/swirl-uk/BiGym2#drive-a-humanoid-with-a-computer-use-agent) · [Preview / 原图](https://github.com/swirl-uk/BiGym2/blob/main/docs/images/teleop.webp)

<img src="../assets/labels/red.svg" alt="rednote" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [A simulated Unitree G1 closes the top drawer in BiGym 2.0](https://www.xiaohongshu.com/explore/6b21f0e3000000000b0391dc) / Skydive 根据头部和双腕相机的三路画面，通过网页控件操纵 G1 推上顶层抽屉。作者称，仿真以 50 Hz 实时运行，一句指令后约 40 秒完成任务。片尾 BiGym 显示成功。

## graspdock

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [GraspDock · G1 grasping workbench](https://github.com/jinjjm/graspdock)

The author reports that Skydive used the browser controls to pick up an object with the simulated G1’s two-finger gripper. The five-finger hand is harder to control. The debug demos replay preset trajectories and do not measure Skydive performance. / 作者报告，Skydive 操作网页控件，成功用仿真 G1 的双指夹爪抓起物体，五指灵巧手更难控制。调试模式回放预设轨迹，不计入 Skydive 的抓取表现。

[![GraspDock · G1 grasping workbench](../assets/thumbnails/graspdock.jpg)](https://github.com/jinjjm/graspdock)

[Launch / 在线体验](https://jinjjm.github.io/graspdock/gripper/) · [Controls / 操作说明](https://github.com/jinjjm/graspdock#使用-skydive-抓取)

## pyrua-skydive

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [PyRUA-Skydive · Multi-camera robot control](https://github.com/DAGroup-PKU/PyRUA-Lean/tree/Skydive)

PyRUA streams multiple camera views to Skydive at 15 Hz. It uses depth to map clicks to 3D positions and turns text and hotkeys into robot commands in LIBERO, RoboDojo and RoboCasa365. The preview shows the project’s RoboDojo environment. / PyRUA 以 15 Hz 向 Skydive 传输多路相机画面，结合深度信息将点击位置映射到三维空间，并把文本与快捷键转换为机械臂指令。支持 LIBERO、RoboDojo 和 RoboCasa365。配图为项目的 RoboDojo 仿真环境。

[![PyRUA-Skydive · Multi-camera robot control](../assets/thumbnails/pyrua-skydive.jpg)](https://github.com/DAGroup-PKU/PyRUA-Lean/tree/Skydive)

[Controls / 操作说明](https://github.com/DAGroup-PKU/PyRUA-Lean/blob/Skydive/docs/skydive/RECIPE.md)

## robotenon-galbot

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [RoboTenon browser console for Galbot G1](https://github.com/Intelligent-Interaction/RoboTenon/tree/main/extensions/robots/skydive_anything/galbot_g1)

The Galbot G1 extension exposes arm controls and three camera views in a browser. Zhiwei’s hardware recording at 00:24 shows Skydive using the console to approach a turquoise case. The repository also documents the standalone console. / 该扩展把银河通用 G1 的机械臂控制和三路相机画面放进一个网页。预览取自 Zhiwei 的真机演示，00:24 可见 Skydive 控制夹爪靠近青色盒子。仓库还介绍了控制台的独立运行方式。

[![RoboTenon browser console for Galbot G1](../assets/thumbnails/robotenon-galbot.jpg)](https://github.com/Intelligent-Interaction/RoboTenon/tree/main/extensions/robots/skydive_anything/galbot_g1)

[Controls / 操作说明](https://github.com/Intelligent-Interaction/RoboTenon/blob/main/extensions/robots/skydive_anything/galbot_g1/README.md)

## roboui

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [RoboUI browser controls for Skydive](https://github.com/RoboAgentLab/RoboAgentLab.github.io/tree/main/web/blog/roboui)

RoboUI runs MuJoCo in the browser and supplies a Skydive prompt for lifting a block. The Touch panel adds fingertip forces to the main and wrist views. Its 18 ALOHA Sim tasks include closing a laptop and opening a jewelry box drawer with either arm. / RoboUI 在浏览器中运行 MuJoCo，提供让 Skydive 抓起方块的提示词。Touch 面板在主视角和腕部画面之外显示指尖受力。另有 18 项 ALOHA Sim 双臂练习，可用任一机械臂合上笔记本电脑或拉开首饰盒底层抽屉。

[![RoboUI browser controls for Skydive](../assets/thumbnails/roboui.jpg)](https://github.com/RoboAgentLab/RoboAgentLab.github.io/tree/main/web/blog/roboui)

[Launch / 在线体验](https://roboagentlab.github.io/blog/roboui/play/) · [Original post / 原帖](https://www.xiaohongshu.com/explore/6b22acfa000000000902fcd6) · [Controls / 操作说明](https://roboagentlab.github.io/blog/roboui/)

## skydive-gui

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Skydive GUI](https://github.com/gulucaptain/skydive-GUI)

This extension of Skydive in Robotics adds fingertip contact maps and external tactile image streams alongside two camera views. The bowl transfer used pointer replay without the Skydive client. / 在 Skydive in Robotics 双相机画面旁加入双指接触热图，也可接入外部触觉图像流。取碗放盘测试使用鼠标操作回放，未调用 Skydive 客户端。

[![Skydive GUI](../assets/thumbnails/skydive-gui.jpg)](https://github.com/gulucaptain/skydive-GUI)

[Controls / 操作说明](https://github.com/gulucaptain/skydive-GUI/blob/main/docs/guide.zh-CN.md) · [Preview / 原图](https://github.com/gulucaptain/skydive-GUI/blob/main/docs/preview.png)

## skydive-humanoid

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Skydive-Humanoid](https://github.com/ShengqianChen/Skydive-Humanoid)

Skydive guides a simulated G1 to move a can to a drawer or blue plate. After five attempts, G1 placed it in the drawer in 37 seconds but failed to close it in the next 118 seconds. The project also includes wxx7777’s H2 simulator with two Sharpa Wave hands. The team reports that Skydive plans both arms in the H2 trial. / Skydive 通过网页控制仿真 G1，将饮料罐放入抽屉或放到蓝盘上。团队报告，经过五次试错，G1 用 37 秒将罐子放入抽屉，随后 118 秒内未能关上抽屉。项目还集成了 wxx7777 的 H2 仿真，配有两只 Sharpa Wave 灵巧手。团队说明 H2 测试由 Skydive 规划双臂动作。

[![Skydive-Humanoid](../assets/thumbnails/skydive-humanoid.jpg)](https://github.com/ShengqianChen/Skydive-Humanoid)

[Launch / 在线体验](https://shengqianchen.github.io/Skydive-Humanoid/) · [Controls / 操作说明](https://github.com/ShengqianChen/Skydive-Humanoid#controls) · [Preview / 原图](https://github.com/ShengqianChen/Skydive-Humanoid/blob/main/docs/media/carry.webp)

<img src="../assets/labels/red.svg" alt="rednote" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Unitree H2 opens a drawer with Sharpa hands in simulation](https://www.xiaohongshu.com/explore/6b2ba1c60000000014019bb5) / 作者介绍，Skydive 根据头部和双腕的彩色与深度画面规划双臂动作。00:07，左手搭上抽屉把手。抓握时，GraspQP 控制器固定手腕，调节每只手的 22 个手指关节。

## skydive-robot-harness

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Skydive Robot Harness · RoboDojo](https://github.com/by-luckk/skydive-robot-harness)

Skydive reads three camera views and types one command at a time to control two X5 arms in Isaac Sim. Seven of ten fixed-layout retests passed. The repository includes prompts, controller versions, failure traces and a script to recompute the results. / Skydive 观察头部和双腕画面，逐条输入指令控制 Isaac Sim 里的双 X5 机械臂。固定布局复测通过 7 项，共 10 项。仓库提供提示词、分版本控制器、失败记录和结果复算脚本。

[![Skydive Robot Harness · RoboDojo](../assets/thumbnails/skydive-robot-harness.jpg)](https://github.com/by-luckk/skydive-robot-harness)

[Protocol / 评测规则](https://github.com/by-luckk/skydive-robot-harness#protocol) · [Controls / 操作说明](https://github.com/by-luckk/skydive-robot-harness#live-skydive)

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Recognize a returning conveyor item](https://github.com/by-luckk/skydive-robot-harness/blob/5d2c9aa7ae20f8143b5f35a8473e24114d8237bb/docs/media/match_and_pick_from_conveyor.mp4) / Skydive 记住传送带上第一个物品的外观，在匹配物品再次出现时将其抓起。第 329 步评测通过，上限为 700 步，得分 100 分。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Stack three bowls in a random layout](https://github.com/by-luckk/skydive-robot-harness/blob/5d2c9aa7ae20f8143b5f35a8473e24114d8237bb/docs/media/stack_bowls_random.mp4) / 任务要求 Skydive 从随机摆放的位置拿起三只碗并叠放。第 498 步指令流结束，上限为 800 步，得分 0 分。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Insert a charger into a power strip](https://github.com/by-luckk/skydive-robot-harness/blob/5d2c9aa7ae20f8143b5f35a8473e24114d8237bb/docs/media/plug_in_charger.mp4) / Skydive 在仿真中尝试将充电器对准插线板的插孔并插入。第 400 步达到步数上限，得分 0 分。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Uncover blocks from memory](https://github.com/by-luckk/skydive-robot-harness/blob/5d2c9aa7ae20f8143b5f35a8473e24114d8237bb/docs/media/cover_blocks.mp4) / Skydive 从左到右盖住三块积木，再凭记忆按红、绿、蓝的顺序揭开。第 587 步评测通过，上限为 800 步，得分 100 分。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Pick a conveyor item by its picture](https://github.com/by-luckk/skydive-robot-harness/blob/a9a5df82b90207e9afc8dab3d390dd679d6f8c31/docs/media/pick_from_conveyor_by_image.mp4) / 任务要求 Skydive 将篮子提起超过 8 厘米，按图找出传送带上的目标物并放进篮子。运行达到 700 步上限，得分为零。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Insert a coin into a coin bank](https://github.com/by-luckk/skydive-robot-harness/blob/078a2cd803f46bbc3ee52c72218f92b513564f4e/docs/media/deposit_coin.mp4) / Skydive 需从支架上取下硬币并对准存钱罐的投币口。G7 版本在第 300 步达到步数上限，未通过评测，上限为 300 步，得分 0 分。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Organize four items on a desk](https://github.com/by-luckk/skydive-robot-harness/blob/5d2c9aa7ae20f8143b5f35a8473e24114d8237bb/docs/media/organize_table.mp4) / Skydive 需将闹钟、摆件和鼠标分别放到抽屉上、底座上和鼠标垫上，再把键盘推入框内。第 778 步指令流结束，上限为 1,000 步，得分 50 分。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Arrange digits to make the largest number](https://github.com/by-luckk/skydive-robot-harness/blob/a9a5df82b90207e9afc8dab3d390dd679d6f8c31/docs/media/arrange_largest_number_random.mp4) / Skydive 需要在底板上从左到右排出最大的数。这次随机布局测试的指令流在第 165 步结束，步数上限为 1,050，得分为零。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Make the largest number in the fixed layout](https://github.com/by-luckk/skydive-robot-harness/blob/5d2c9aa7ae20f8143b5f35a8473e24114d8237bb/docs/media/arrange_largest_number.mp4) / Skydive 把数字从大到小排到底板上。这次采用固定布局，另有随机布局的尝试记录。第 506 步评测通过，上限为 1,050 步，得分 100 分。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Order five nesting dolls by size](https://github.com/by-luckk/skydive-robot-harness/blob/5d2c9aa7ae20f8143b5f35a8473e24114d8237bb/docs/media/sort_nesting_dolls_by_size.mp4) / 任务要求 Skydive 将五个套娃从左到右按从小到大的顺序排成一行。第 214 步指令流结束，上限为 1,050 步，得分 0 分。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Complete the equation and reset the arm](https://github.com/by-luckk/skydive-robot-harness/blob/a9a5df82b90207e9afc8dab3d390dd679d6f8c31/docs/media/solve_equation.mp4) / Skydive 选出缺失的数字或运算符，放到指定位置后复位机械臂。评测器在第 189 步判定通过，满分 100 分，步数上限为 300。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Match nuts to bolts by color](https://github.com/by-luckk/skydive-robot-harness/blob/078a2cd803f46bbc3ee52c72218f92b513564f4e/docs/media/fasten_screws.mp4) / Skydive 需按颜色配对螺母与螺栓，再逐个拧紧。G6 版本在第 319 步指令流结束，未通过评测，上限为 1900 步，得分 0 分。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Pack four eggs and close the lid](https://github.com/by-luckk/skydive-robot-harness/blob/078a2cd803f46bbc3ee52c72218f92b513564f4e/docs/media/fill_egg_holder.mp4) / Skydive 需将篮子里的四枚鸡蛋移入蛋盒，再盖上盒盖。G6 版本在第 665 步指令流结束，未通过评测，上限为 700 步，得分 25 分。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Fold clothes](https://github.com/by-luckk/skydive-robot-harness/blob/078a2cd803f46bbc3ee52c72218f92b513564f4e/docs/media/fold_clothes.mp4) / Skydive 需把摊开的衣物整齐叠好。G9 版本在第 500 步达到步数上限，未通过评测，上限为 500 步，得分 20 分。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Fold clothes in a random layout](https://github.com/by-luckk/skydive-robot-harness/blob/078a2cd803f46bbc3ee52c72218f92b513564f4e/docs/media/fold_clothes_random.mp4) / Skydive 需在随机布局中把摊开的衣物整齐叠好。G6 版本在第 500 步达到步数上限，未通过评测，上限为 500 步，得分 0 分。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Lift and hold a pair of scissors](https://github.com/by-luckk/skydive-robot-harness/blob/078a2cd803f46bbc3ee52c72218f92b513564f4e/docs/media/general_pickup.mp4) / Skydive 需夹住剪刀并提起至少 100 毫米，保持夹持。v1 版本在第 130 步通过评测，上限为 200 步，得分 100 分。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Mug hanging stops before the step limit](https://github.com/by-luckk/skydive-robot-harness/blob/38cf8546ccc0cbb56b8152f796c116f6b2fcf8cb/docs/media/hang_mugs_random.mp4) / Skydive 尝试把所有杯子挂上杯架。G12 记录在第 355 步以 policy\_eof 结束，未达到 800 步上限，得分为零。日志未说明指令中断原因。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Hang mugs on a rack](https://github.com/by-luckk/skydive-robot-harness/blob/078a2cd803f46bbc3ee52c72218f92b513564f4e/docs/media/hang_mugs.mp4) / Skydive 需将所有带柄杯子挂上杯架。G6 版本在第 295 步指令流结束，未通过评测，上限为 800 步，得分 0 分。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Fit three tubes into a rack](https://github.com/by-luckk/skydive-robot-harness/blob/078a2cd803f46bbc3ee52c72218f92b513564f4e/docs/media/insert_tubes.mp4) / Skydive 需把三根管子放入支架，松开夹爪并让双臂复位。v8 版本在第 459 步通过评测，上限为 500 步，得分 100 分。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Pass a key between arms and turn it](https://github.com/by-luckk/skydive-robot-harness/blob/5d2c9aa7ae20f8143b5f35a8473e24114d8237bb/docs/media/insert_key.mp4) / 任务要求 Skydive 拿起钥匙，交给另一只机械臂，再插入锁孔并转动。第 300 步达到步数上限，得分 15 分。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Declare a kong in mahjong](https://github.com/by-luckk/skydive-robot-harness/blob/078a2cd803f46bbc3ee52c72218f92b513564f4e/docs/media/make_kong.mp4) / Skydive 需等对手打出目标牌，再用手中的同类牌开杠。G6 版本在第 581 步指令流结束，未通过评测，上限为 600 步，得分 0 分。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Sort cars, watches and toys by instruction](https://github.com/by-luckk/skydive-robot-harness/blob/5d2c9aa7ae20f8143b5f35a8473e24114d8237bb/docs/media/classify_objects_by_language.mp4) / Skydive 将汽车放入左篮、手表放入中篮、木制玩具放入右篮，随后让机械臂复位。第 999 步评测通过，上限为 1,100 步，得分 100 分。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Pack objects facing left](https://github.com/by-luckk/skydive-robot-harness/blob/078a2cd803f46bbc3ee52c72218f92b513564f4e/docs/media/pack_objects_into_box.mp4) / Skydive 需把所有物品放进箱子，让正面统一朝左。G8 版本在第 612 步指令流结束，未通过评测，上限为 1300 步，得分 10 分。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Pack items facing left in a random layout](https://github.com/by-luckk/skydive-robot-harness/blob/5d2c9aa7ae20f8143b5f35a8473e24114d8237bb/docs/media/pack_objects_into_box_random.mp4) / Skydive 尝试将随机摆放的物品全部装箱，并让每件物品的正面朝左。第 623 步指令流结束，上限为 1,300 步，得分 10 分。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Match stacking toys to pegs](https://github.com/by-luckk/skydive-robot-harness/blob/a9a5df82b90207e9afc8dab3d390dd679d6f8c31/docs/media/play_stacking_toy.mp4) / Skydive 尝试将每个玩具部件套上对应立柱。提交 44 次后，指令流在第 769 步结束，步数上限为 1,200，得分为零。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Hold a pen cup while filling it](https://github.com/by-luckk/skydive-robot-harness/blob/a9a5df82b90207e9afc8dab3d390dd679d6f8c31/docs/media/fill_pen_holder.mp4) / 任务要求 Skydive 用一只机械臂握住笔筒，另一只把笔逐一放入，再放下笔筒。指令流在第 755 步结束，步数上限为 1,100，得分 40，未通过。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Pour into bowls by color and position](https://github.com/by-luckk/skydive-robot-harness/blob/5d2c9aa7ae20f8143b5f35a8473e24114d8237bb/docs/media/pour_by_language.mp4) / 任务指定紫瓶对黑碗、红瓶对白碗、青瓶对棕碗，还要求按序号选择对应瓶碗，倒完后复位。第 583 步指令流结束，上限为 800 步，得分 0 分。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Pour balls from a cup into a vase](https://github.com/by-luckk/skydive-robot-harness/blob/078a2cd803f46bbc3ee52c72218f92b513564f4e/docs/media/pour_balls_into_vase.mp4) / Skydive 需将杯子里的所有小球倒进花瓶。G6 版本在第 422 步指令流结束，未通过评测，上限为 600 步，得分 0 分。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Pour liquid from a bottle into a cup](https://github.com/by-luckk/skydive-robot-harness/blob/078a2cd803f46bbc3ee52c72218f92b513564f4e/docs/media/pour_liquid_into_cup.mp4) / Skydive 需控制瓶身倾角，把液体倒入杯中。G6 版本在第 201 步指令流结束，未通过评测，上限为 400 步，得分 0 分。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Pour liquid from a bottle into a cup in a random layout](https://github.com/by-luckk/skydive-robot-harness/blob/078a2cd803f46bbc3ee52c72218f92b513564f4e/docs/media/pour_liquid_into_cup_random.mp4) / Skydive 需在随机布局中控制瓶身倾角，把液体倒入杯中。G6 版本在第 400 步达到步数上限，未通过评测，上限为 400 步，得分 0 分。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Press buttons according to number cards](https://github.com/by-luckk/skydive-robot-harness/blob/078a2cd803f46bbc3ee52c72218f92b513564f4e/docs/media/press_by_number.mp4) / Skydive 需按卡片指示的次数按下左侧和中间的红键，每组用蓝键确认。v3 版本在第 570 步通过评测，上限为 700 步，得分 100 分。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Align a T-shaped block with its target](https://github.com/by-luckk/skydive-robot-harness/blob/a9a5df82b90207e9afc8dab3d390dd679d6f8c31/docs/media/push_T_random.mp4) / Skydive 尝试推动 T 形积木，让它与灰色 T 形底板重合。指令流在第 201 步结束，步数上限为 600，得分为零。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Slide a T into its outline](https://github.com/by-luckk/skydive-robot-harness/blob/078a2cd803f46bbc3ee52c72218f92b513564f4e/docs/media/push_T.mp4) / Skydive 需不抬起红色 T 形块，通过推移对齐位置和角度。v8 版本在第 303 步通过评测，上限为 600 步，得分 100 分。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Drop bottles into a bin](https://github.com/by-luckk/skydive-robot-harness/blob/078a2cd803f46bbc3ee52c72218f92b513564f4e/docs/media/put_bottles_into_dustbin.mp4) / Skydive 需拾起瓶子放入垃圾桶，必要时在双手间交接。G6 版本在第 487 步通过评测，上限为 700 步，得分 100 分。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Repeat a demonstrated sorting sequence](https://github.com/by-luckk/skydive-robot-harness/blob/5d2c9aa7ae20f8143b5f35a8473e24114d8237bb/docs/media/imitate_sorting_sequence.mp4) / Skydive 需要观察并记住物品的摆放顺序，再按原顺序将对应物品放进篮子。第 12 步评测未通过，上限为 1,600 步，得分 0 分。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Line up blocks using a set square](https://github.com/by-luckk/skydive-robot-harness/blob/5d2c9aa7ae20f8143b5f35a8473e24114d8237bb/docs/media/align_blocks.mp4) / Skydive 需要借助三角尺的直边将三块积木推成一排，再让机械臂复位。第 200 步达到步数上限，得分 0 分。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Sort five nesting dolls by size in a random layout](https://github.com/by-luckk/skydive-robot-harness/blob/078a2cd803f46bbc3ee52c72218f92b513564f4e/docs/media/sort_nesting_dolls_by_size_random.mp4) / Skydive 需在随机布局中从左到右按从小到大的顺序排好五个套娃。G6 版本在第 739 步指令流结束，未通过评测，上限为 1050 步，得分 0 分。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Stack blocks with different textures](https://github.com/by-luckk/skydive-robot-harness/blob/078a2cd803f46bbc3ee52c72218f92b513564f4e/docs/media/stack_blocks.mp4) / Skydive 需将三块纹理不同的积木叠在一起。G6 版本在第 526 步通过评测，上限为 550 步，得分 100 分。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Nest three bowls](https://github.com/by-luckk/skydive-robot-harness/blob/078a2cd803f46bbc3ee52c72218f92b513564f4e/docs/media/stack_bowls.mp4) / Skydive 需把三只碗逐一套在一起。G8 版本在第 655 步通过评测，上限为 800 步，得分 100 分。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Stack blue, yellow and orange blocks in order](https://github.com/by-luckk/skydive-robot-harness/blob/38cf8546ccc0cbb56b8152f796c116f6b2fcf8cb/docs/media/stack_blocks_by_language.mp4) / G12 测试要求 Skydive 从下到上按蓝、黄、橙叠放积木，再让机械臂复位。评测器在第 364 步判定通过，步数上限为 400。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Put away headphones and a laptop](https://github.com/by-luckk/skydive-robot-harness/blob/078a2cd803f46bbc3ee52c72218f92b513564f4e/docs/media/store_laptop_and_headphones.mp4) / Skydive 需将耳机挂到支架上，合上笔记本电脑并插入立式支架。G6 版本在第 551 步指令流结束，未通过评测，上限为 800 步，得分 0 分。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Put away headphones and a laptop in a random layout](https://github.com/by-luckk/skydive-robot-harness/blob/078a2cd803f46bbc3ee52c72218f92b513564f4e/docs/media/store_laptop_and_headphones_random.mp4) / Skydive 需在随机布局中将耳机挂到支架上，合上笔记本电脑并插入立式支架。G6 版本在第 400 步指令流结束，未通过评测，上限为 800 步，得分 0 分。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Swap two blocks using a middle pad](https://github.com/by-luckk/skydive-robot-harness/blob/078a2cd803f46bbc3ee52c72218f92b513564f4e/docs/media/swap_blocks.mp4) / Skydive 需利用中间垫交换方块，每次放好后按下按钮。v7 版本在第 470 步通过评测，上限为 700 步，得分 100 分。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Swap two T-shaped blocks](https://github.com/by-luckk/skydive-robot-harness/blob/5d2c9aa7ae20f8143b5f35a8473e24114d8237bb/docs/media/swap_T.mp4) / Skydive 需要交换两块积木的位置，并按各自目标位置要求的朝向放下。第 400 步达到步数上限，得分 0 分。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Hand over a broom and sweep blocks](https://github.com/by-luckk/skydive-robot-harness/blob/078a2cd803f46bbc3ee52c72218f92b513564f4e/docs/media/sweep_blocks.mp4) / Skydive 需把扫帚交给右手，再配合簸箕清扫桌面物体。G6 版本在第 589 步指令流结束，未通过评测，上限为 1000 步，得分 0 分。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Hand over a broom and sweep objects in a random layout](https://github.com/by-luckk/skydive-robot-harness/blob/078a2cd803f46bbc3ee52c72218f92b513564f4e/docs/media/sweep_blocks_random.mp4) / Skydive 需在随机布局中把扫帚交给右手，再配合簸箕清扫桌面物体。G6 版本在第 1000 步达到步数上限，未通过评测，上限为 1000 步，得分 0 分。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Stack three blocks with different textures](https://github.com/by-luckk/skydive-robot-harness/blob/a9a5df82b90207e9afc8dab3d390dd679d6f8c31/docs/media/stack_blocks_random.mp4) / Skydive 需要把随机摆放的三块不同纹理积木叠起来。指令流在第 144 步结束，步数上限为 550，得分为零。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Group objects across three baskets](https://github.com/by-luckk/skydive-robot-harness/blob/5d2c9aa7ae20f8143b5f35a8473e24114d8237bb/docs/media/classify_objects.mp4) / Skydive 将物品分类放进三个篮子，指令没有指定各类物品对应的篮子。第 1,038 步评测通过，上限为 1,100 步，得分 100 分。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Play tic-tac-toe as the first player](https://github.com/by-luckk/skydive-robot-harness/blob/a9a5df82b90207e9afc8dab3d390dd679d6f8c31/docs/media/play_tic_tac_toe.mp4) / Skydive 在井字棋对局中先手落子。评测器在第 547 步给出 50 分并判定未通过，步数上限为 1,100。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Toast two slices in a fixed layout](https://github.com/by-luckk/skydive-robot-harness/blob/5d2c9aa7ae20f8143b5f35a8473e24114d8237bb/docs/media/make_toast.mp4) / 固定布局中，Skydive 需要将两片面包放入烤面包机，再压下拨杆。第 586 步指令流结束，上限为 1,400 步，得分 0 分。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Load a toaster in a random layout](https://github.com/by-luckk/skydive-robot-harness/blob/5d2c9aa7ae20f8143b5f35a8473e24114d8237bb/docs/media/make_toast_random.mp4) / Skydive 尝试从随机位置取出两片面包，放进烤面包机并压下拨杆。第 386 步指令流结束，上限为 1,400 步，得分 0 分。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Return tools to their slots](https://github.com/by-luckk/skydive-robot-harness/blob/5d2c9aa7ae20f8143b5f35a8473e24114d8237bb/docs/media/store_tools_in_toolbox.mp4) / Skydive 需要辨认工具箱内的槽位，放回对应的工具并复位机械臂。第 737 步指令流结束，上限为 900 步，得分 0 分。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Build a tower with blocks and boards](https://github.com/by-luckk/skydive-robot-harness/blob/5d2c9aa7ae20f8143b5f35a8473e24114d8237bb/docs/media/build_tower.mp4) / 任务要求 Skydive 将木板和木块组合堆叠成塔。第 667 步指令流结束，上限为 1,050 步，得分 0 分。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Play the xylophone from left to right](https://github.com/by-luckk/skydive-robot-harness/blob/5d2c9aa7ae20f8143b5f35a8473e24114d8237bb/docs/media/play_Xylophone.mp4) / Skydive 需要先抓住琴槌，再从左到右逐一敲击琴键。第 455 步指令流结束，上限为 500 步，得分 0 分。

## skydivelab

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [SkydivetoLab · Bottle pickup and dual-arm pipetting](https://github.com/HaochengWang23/SkydiveLab)

Using the unofficial Freefall client, Skydive guided a simulated Panda arm from two camera views and lifted a bottle 139 mm with proximity-based grasp assistance. In a separate AutoBio trial, Skydive used eight skills to pipette with two arms. The short previews replay logged commands and omit agent wait time. / Skydive 通过非官方客户端 Freefall 观察双路画面，操控仿真 Panda 机械臂将瓶子提起 139 毫米，仿真器在夹爪接近物体时辅助抓取。另一次 AutoBio 实验中，Skydive 调用八次技能，操控双臂完成移液。短预览按指令记录回放，省略了智能体等待时间。

[![SkydivetoLab · Bottle pickup and dual-arm pipetting](../assets/thumbnails/skydivelab.jpg)](https://github.com/HaochengWang23/SkydiveLab)

[Protocol / 评测规则](https://github.com/HaochengWang23/SkydiveLab/blob/60120af7cf6939440f45e6bc030beb1b0ffdddfb/evidence/skydive-direct-pick-seed17.json) · [Controls / 操作说明](https://github.com/HaochengWang23/SkydiveLab/blob/60120af7cf6939440f45e6bc030beb1b0ffdddfb/docs/AGENT_OPTIONS.md)

<img src="../assets/labels/others.svg" alt="Others" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [SkydivetoLab: From Screen Actions to Robot Motion and Scientific Measurements](https://arxiv.org/abs/2612.40507) / 团队用 200 次试验比较了十种智能体。Skydive 通过 Freefall 操控鼠标，在八次机器人仿真中通过六次。试管转移、移液和合盖各两次均通过，管盖任务两次均失败。此前五次成功旋盖来自另一组实验。

<img src="../assets/labels/red.svg" alt="rednote" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [SkydivetoLab · Five lab demonstrations in one recording](https://www.xiaohongshu.com/explore/6b27a25b000000000c00e74b) / 团队在五段演示中展示了跨架转移试管、搬运烧杯和双臂旋开管盖等任务。机械臂片段按 Skydive 的操作记录回放，省略了等待时间。仪器操作片段来自模拟器录屏。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [AutoBio · Two simulated arms unscrew a centrifuge tube cap](https://github.com/HaochengWang23/SkydivetoLab/blob/f4937529365d27c362297c5eaa0838c41f837fc0/dist/media/skydive-cap-removal-seed101-1x.mp4) / Skydive 通过非官方客户端 Freefall 根据截图选择七个预设动作。一只机械臂扶住离心管，另一只旋松并提起管盖。五次仿真均通过 AutoBio 判定，录像展示种子 101 的试验。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [AutoBio · Transfer a test tube between racks](https://github.com/HaochengWang23/SkydivetoLab/blob/6abc93064e3c3a7a6766dc2a067d76d2f99d442a/dist/media/skydive-tube-transfer-seed101-1x.mp4) / Skydive 通过非官方客户端 Freefall 操控仿真机械臂转移试管。视频展示种子 101 的回放。5 次试验中有 4 次通过位置与高度检查，判分未覆盖全部松爪和安全条件。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Moving a beaker to a target in MuJoCo](https://github.com/HaochengWang23/SkydivetoLab/blob/5f73ce8b3c98f3b609a7704fbcec3fc9d7fb8fce/dist/media/skydive-beaker-transport-seed17-1x.mp4) / 在一次仿真测试中，Skydive 通过非官方客户端 Freefall 搬运烧杯并撤回夹爪，四项检查全部通过，仿真用时 8.4 秒。仿真器提供高层动作，并在夹爪靠近物体时辅助抓取。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [SkydivetoLab · Simulated dual-arm pipetting](https://github.com/HaochengWang23/SkydivetoLab/blob/5f73ce8b3c98f3b609a7704fbcec3fc9d7fb8fce/dist/media/skydive-autobio-pipette-seed17-1x.mp4) / 作者报告，Skydive 通过非官方客户端 Freefall 使用 AutoBio 的高层控制接口。双臂移液任务通过仿真器判定，仿真用时 14.23 秒。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [SkydivetoLab · Closing a simulated thermal cycler lid](https://github.com/HaochengWang23/SkydivetoLab/blob/5f73ce8b3c98f3b609a7704fbcec3fc9d7fb8fce/dist/media/skydive-autobio-thermal-seed17-1x.mp4) / 作者报告，Skydive 通过非官方客户端 Freefall 使用 AutoBio 的高层控制接口。合盖任务通过仿真器判定，仿真用时 21.2 秒。

## skylive-so-arm101

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [skylive-so-arm101](https://github.com/monicaffy108-alt/skylive-so-arm101)

The guide asks Skydive to move a red block into a box using browser controls for the arm and gripper. The server defaults to a mock arm. The repository includes a serial driver but shows no Skydive hardware trial. / 作者给出的 Skydive 示例任务是点击网页上的机械臂和夹爪控件，将红色方块放入盒中。服务默认模拟机械臂。仓库已提供串口驱动，尚未展示 Skydive 真机实测。

[Controls / 操作说明](https://github.com/monicaffy108-alt/skylive-so-arm101#use-with-skydive)

## skyrua

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [SkyRUA](https://github.com/HexaFuture/SkyRUA)

A browser shows RoboDojo camera views and a Python editor for controlling two arms. The simulation pauses between commands while the operator inspects the scene. The updated panel lets the operator set a goal and select a control mode. The FR3 driver now supports impedance control and an adjustable gripper opening limit. / 网页并排显示 RoboDojo 相机画面和 Python 编辑器，操作者可编写代码控制双臂。代码执行间隙仿真暂停，便于观察场景。新版面板可设置目标和控制模式，FR3 驱动新增阻抗控制和可调的夹爪开度上限。

[![SkyRUA](https://raw.githubusercontent.com/HexaFuture/SkyRUA/main/docs/skyrua_demo1.webp)](https://github.com/HexaFuture/SkyRUA)

[Original post / 原帖](https://www.xiaohongshu.com/explore/6b212c73000000002a005eb8) · [Controls / 操作说明](https://github.com/HexaFuture/SkyRUA) · [Preview / 原图](https://github.com/HexaFuture/SkyRUA/blob/main/docs/skyrua_demo1.webp)

<img src="../assets/labels/red.svg" alt="rednote" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [SkyRUA · Play tic-tac-toe and the xylophone side by side](https://www.xiaohongshu.com/explore/6b249aa9000000000b0077d1) / Skydive 在 SkyRUA 中为两个 RoboDojo 场景编写 Python 代码，一组双臂在井字棋盘上放圆环，另一组敲木琴。01:18 和 01:22，木琴和井字棋任务先后获得 100 分。

<img src="../assets/labels/red.svg" alt="rednote" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Run two RoboDojo tasks side by side](https://www.xiaohongshu.com/explore/6b215b36000000000401c17b) / Skydive 在同一网页为两个仿真场景编写 Python，按红、绿、蓝顺序揭杯，并把数字排成最大数。RoboDojo 两项均给出 100 分。

<img src="../assets/labels/red.svg" alt="rednote" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Pass a broom between arms to sweep blocks](https://www.xiaohongshu.com/explore/6b224144000000000202d4c6) / Skydive 在 SkyRUA 中编写 Python 指令，让左臂夹起扫帚，再交给右臂。RoboDojo 的任务目标是把彩色积木扫进簸箕。

<img src="../assets/labels/red.svg" alt="rednote" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Stack three bowls in RoboDojo](https://www.xiaohongshu.com/explore/6b212e30000000000d006196) / Skydive 在网页中编写并运行 Python 代码，控制仿真双臂把三只碗叠在一起。02:36，RoboDojo 显示任务成功，得分 100，共 203 个仿真步。

## threadrua

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [ThreadRUA](https://github.com/cskrren/ThreadRUA)

Built on SkyRUA, ThreadRUA gives each simulated arm its own Python session. Skydive can start the right arm’s next move while the left arm is still retreating. / ThreadRUA 在 SkyRUA 基础上为两只仿真机械臂各设一个 Python 会话。左臂还在回撤时，Skydive 就能通过浏览器让右臂开始下一步动作。

[![ThreadRUA](../assets/thumbnails/threadrua.jpg)](https://github.com/cskrren/ThreadRUA)

[Controls / 操作说明](https://github.com/cskrren/ThreadRUA#quick-start) · [Preview / 原图](https://github.com/cskrren/ThreadRUA/blob/main/docs/preview.png)

<img src="../assets/labels/red.svg" alt="rednote" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [ThreadRUA sorts digits while planning the next grasp](https://www.xiaohongshu.com/explore/6b22a3db000000000202e640) / 两只仿真机械臂按降序排列数字时，Skydive 在独立的 Python 编辑器里编写下一次抓取指令。录像并排展示相机画面、执行中的命令和等待执行的代码。

## dexjoco

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [SkyDive × DexJoCo](https://github.com/Liang-ZX/SkyDive-RUA-DexJoCo)

A browser interface and prompts let Skydive control simulated Allegro hands with a keyboard. The preview shows a scripted peg lift, not a completed insertion by Skydive. / 项目提供浏览器控制台和提示词，供 Skydive 通过键盘操控仿真 Allegro 灵巧手。预览展示脚本抬起销钉，尚无 Skydive 完成插销的实测结果。

[![SkyDive × DexJoCo](../assets/thumbnails/dexjoco.jpg)](https://github.com/Liang-ZX/SkyDive-RUA-DexJoCo)

[Controls / 操作说明](https://github.com/Liang-ZX/SkyDive-RUA-DexJoCo/blob/main/Skydive.md) · [Preview / 原图](https://github.com/Liang-ZX/SkyDive-RUA-DexJoCo/blob/main/preview.png)

<img src="../assets/labels/red.svg" alt="rednote" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [DexJoCo hand reaches for a tablet keypad](https://www.xiaohongshu.com/explore/6b217a240000000013005f4c) / 仿真灵巧手伸向倾斜平板上的数字键。梁志烜报告，Skydive 还会自主选择观察视角。片段不足以确认解锁成功。

## embodied-rua-skydive

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Embodied RUA Skydive](https://github.com/FBddcz/Embodied-RUA-Skydive)

The browser console provides camera views, keyboard controls and trial logs for Panda, LIBERO and DexJoCo tasks. In DexJoCo, users can switch between two Allegro hands, move individual fingers and adjust 16 joints per hand to operate a microwave or finish the last two moves of the Tower of Hanoi. The guide does not report an official Skydive client trial. / 行知为 Panda、LIBERO 和 DexJoCo 任务提供相机画面、键盘控制和操作日志。DexJoCo 面板可切换左右两只 Allegro 灵巧手，逐指屈伸或微调每只手的 16 个关节，用于操作微波炉或完成汉诺塔的最后两步。指南未报告官方 Skydive 客户端的实测结果。

[![Embodied RUA Skydive](../assets/thumbnails/embodied-rua-skydive.jpg)](https://github.com/FBddcz/Embodied-RUA-Skydive)

[Controls / 操作说明](https://github.com/FBddcz/Embodied-RUA-Skydive#controls) · [Preview / 原图](https://github.com/FBddcz/Embodied-RUA-Skydive/blob/main/docs/media/panda-desktop.png)

## robo-panda

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [robo-panda](https://github.com/vegetabledogzy/robo-panda)

Skydive can operate the MuJoCo arms through the Mac desktop. Practice 5.5 keeps 20 tasks and adds eight, including pipetting, conveyor sorting and circuit diagnosis. The separate 48-instruction benchmark supports up to 16 browser workers. Six household tasks are scored separately. The local console supports mixed pairs such as Panda and Sawyer. / Skydive 可通过 Mac 桌面操作 MuJoCo 仿真机械臂。Practice 5.5 保留 20 项练习，新增微量分液、传送带分拣、电路板排障等 8 项挑战。独立的 48 条指令基准最多可并行运行 16 个浏览器环境。六项家务任务单独计分，本地控制台支持 Panda 和 Sawyer 等不同机械臂配对。

[![robo-panda](https://raw.githubusercontent.com/vegetabledogzy/robo-panda/main/media/preview.gif)](https://github.com/vegetabledogzy/robo-panda)

[Launch / 在线体验](https://vegetabledogzy.github.io/robo-panda/bench.html) · [Protocol / 评测规则](https://github.com/vegetabledogzy/robo-panda/blob/main/docs/BLIND.md) · [Controls / 操作说明](https://github.com/vegetabledogzy/robo-panda/blob/main/docs/README.zh-CN.md#在-mac-上交给桌面-agent)

<img src="../assets/labels/red.svg" alt="rednote" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Stack three colors with two arms](https://www.xiaohongshu.com/explore/6b20b6b1000000001100de51) / 作者参照 RoboDojo 搭建了 MuJoCo 场景。00:35，右臂把蓝块移到红绿两块上方，腕部视角显示对齐情况。

### [Scripted walkthroughs / 脚本演示](https://github.com/vegetabledogzy/robo-panda/blob/main/docs/README.zh-CN.md#更多练习场景)

These scripted clips demonstrate the tasks. / 以下为脚本回放，不计入 Skydive 实测。

[Original frame source / 截图来自作者的演示预览](https://github.com/vegetabledogzy/robo-panda/blob/main/media/preview.gif)

<table>
<tr>
<td width="50%" valign="top"><a href="https://vegetabledogzy.github.io/robo-panda/media/stack.mp4"><img src="../assets/frames/panda-stack.jpg" width="100%" alt="三色堆叠" title="预览 00:01" align="absmiddle"></a><br><img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <a href="https://vegetabledogzy.github.io/robo-panda/media/stack.mp4">Stack three cubes / 三色堆叠</a><br><a href="https://vegetabledogzy.github.io/robo-panda/sim.html?task=stack">Try it / 试一试 →</a></td>
<td width="50%" valign="top"><a href="https://vegetabledogzy.github.io/robo-panda/media/swap.mp4"><img src="../assets/frames/panda-swap.jpg" width="100%" alt="交换方块" title="预览 00:03" align="absmiddle"></a><br><img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <a href="https://vegetabledogzy.github.io/robo-panda/media/swap.mp4">Swap the blocks / 交换方块</a><br><a href="https://vegetabledogzy.github.io/robo-panda/sim.html?task=swap">Try it / 试一试 →</a></td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://vegetabledogzy.github.io/robo-panda/media/cover.mp4"><img src="../assets/frames/panda-cover.jpg" width="100%" alt="遮挡记忆" title="预览 00:06" align="absmiddle"></a><br><img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <a href="https://vegetabledogzy.github.io/robo-panda/media/cover.mp4">Find the hidden colors / 遮挡记忆</a><br><a href="https://vegetabledogzy.github.io/robo-panda/sim.html?task=cover">Try it / 试一试 →</a></td>
<td width="50%" valign="top"><a href="https://vegetabledogzy.github.io/robo-panda/media/tubes.mp4"><img src="../assets/frames/panda-tubes.jpg" width="100%" alt="试管入架" title="预览 00:08" align="absmiddle"></a><br><img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <a href="https://vegetabledogzy.github.io/robo-panda/media/tubes.mp4">Fill the rack / 试管入架</a><br><a href="https://vegetabledogzy.github.io/robo-panda/sim.html?task=tubes">Try it / 试一试 →</a></td>
</tr>
</table>

## skydive-in-robotics

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Skydive in Robotics](https://github.com/619lyz/skydive-in-robotics)

The browser simulator offers five single-arm MuJoCo tasks and two tasks for a pair of Panda arms, lifting a pot and stacking two blocks. The arms move independently by default. Sync mode sends the same movement or gripper command to both arms. / 网页仿真器提供 5 项单臂任务和 2 项双臂任务。两台 Panda 机械臂可在 MuJoCo 中抬锅或堆叠两块积木。默认分别控制两臂，开启同步后，两臂会收到相同的移动或夹爪指令。

[![Skydive in Robotics](../assets/thumbnails/skydive-in-robotics.jpg)](https://github.com/619lyz/skydive-in-robotics)

[Launch / 在线体验](https://619lyz.github.io/skydive-in-robotics/#sim) · [Protocol / 评测规则](https://www.xiaohongshu.com/explore/6b21485c000000002503b4e5) · [Controls / 操作说明](https://github.com/619lyz/skydive-in-robotics/blob/main/docs/guide.zh-CN.md) · [Preview / 原图](https://github.com/619lyz/skydive-in-robotics/blob/main/docs/preview.png)

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Move the black bowl onto the plate](https://github.com/619lyz/skydive-in-robotics/blob/main/docs/demos/bowl-on-plate.gif) / 仿真 Panda 把黑碗移到白盘上，腕部相机能看到碗落在盘沿内侧。作者以三倍速展示操作。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Slide the blue ring over the peg](https://github.com/619lyz/skydive-in-robotics/blob/main/docs/demos/ring-on-peg.gif) / Panda 提起蓝色圆环并将它套到橙色立柱上。腕部视角能看到柱头从环中露出，录像为三倍速。

## skydive-robot-use

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [Skydive Robot Use](https://github.com/MuQY1818/Skydive-Robot-Use)

Use the same MuJoCo control panel as Skydive to steer a Panda arm, sort cubes or pull open a microwave door. / 你和 Skydive 可以用同一套 MuJoCo 控制面板操控 Panda 机械臂，试试分拣方块或拉开微波炉门。

[![Skydive Robot Use](../assets/thumbnails/skydive-robot-use.jpg)](https://github.com/MuQY1818/Skydive-Robot-Use)

[Controls / 操作说明](https://github.com/MuQY1818/Skydive-Robot-Use#用桌面智能体测试) · [Preview / 原图](https://github.com/MuQY1818/Skydive-Robot-Use/blob/main/screenshots/opening.png)

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> [Sort two cubes](https://github.com/MuQY1818/Skydive-Robot-Use/blob/main/prompts/blocks.txt) / 把橙块放进绿框、蓝块放进黄框。等两块都完全入框，松开并抬起夹爪后停止。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> [Open the microwave](https://github.com/MuQY1818/Skydive-Robot-Use/blob/main/prompts/microwave.txt) / 抓住竖把手，把门拉到接近 90°，再松开并退离。遇阻时根据画面调整手腕，不重置场景。

## skydive2robot

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <img src="../assets/labels/skydive.svg" alt="Skydive" height="19" align="absmiddle"> [skydive2robot](https://github.com/Hooraydaydayup/skydive2robot)

Skydive uses clicks or sustained presses to move two simulated ARX X5 arms in RoboDojo. The console shows a head camera and two wrist views. The recorded attempt did not complete the pickup. / Skydive 通过单击或长按网页按钮控制 RoboDojo 中的 ARX X5 仿真双臂。控制台同步显示头部和双腕视角，作者公开的这次尝试未能完成抓取。

[![skydive2robot](../assets/thumbnails/skydive2robot.jpg)](https://github.com/Hooraydaydayup/skydive2robot)

[Controls / 操作说明](https://github.com/Hooraydaydayup/skydive2robot/blob/main/SKYDIVE_PROMPT_HOLD.txt) · [Preview / 原图](https://github.com/Hooraydaydayup/skydive2robot/blob/main/demo/hold-control.png)
