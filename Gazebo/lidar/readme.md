## LiDAR

![lidar](media/lidar.png)

### Gazebo

```
<lidar>
    <scan>
        <horizontal>
        <samples>640</samples>
        <resolution>1</resolution>
        <min_angle>-1.396263</min_angle>
        <max_angle>7.396263</max_angle>
        </horizontal>
        <vertical>
        <samples>1</samples>
        <resolution>1</resolution>
        <min_angle>-0.00009</min_angle>
        <max_angle>1</max_angle>
        </vertical>
    </scan>
    <range>
        <min>0.08</min>
        <max>30.0</max>
        <resolution>0.01</resolution>
    </range>
</lidar>
```

Samples : hoe vaak de lidar scant <br/>
min_angle : Wat de minimale waarde is van de hoek <br/>
max_angle : Wat de maximale waarde is van de hoek <br/>

### Python

Dependencies Python </br>

Ik heb zelf een beetje problemen gehad met het installeren van `transport13` in python. Docker wou de dependency niet zien om hem te installeren. Dus heb ik helemaal opnieuw moeten installeren.

```
sudo apt install python3-gz-transport13
```

### Start je het porgramma op?

```
sm gz playground.sdf
```

```
python3 lidar.py
```
