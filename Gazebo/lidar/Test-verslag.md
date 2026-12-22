## Test-verslag

### Lidar

In deze test heb ik vier dingen getest in mijn code. Dit heb ik gedaan doormiddel van een Unittest. Ik heb voor het project een Lidar geprogrameert. Die stuurt data door naar een Python imshow. Die data wou ik controleren of het goed was en of het realiteit was tot hoe een normale Lidar reageert. Hier voor heb ik de Unittest library gebruikt.

Ik heb getest:

1. Of de Lidar data binnen komt
2. Of er leegen data binnen komt
3. Of er ruis tussen de data voor komt
4. Of er oneindige nummer in de data voor komt

#### Lidar data binnen komt
```
def test_valid_lidar_data(self):
    ranges = np.linspace(1.0, 5.0, 100).tolist()
    scan = MockLaserScan(ranges, -np.pi/4, np.pi/4)
    lidar_callback(scan)
    cv2.imshow.assert_called_once()
    cv2.waitKey.assert_called_once()

```
#### leegte in data
```

def test_empty_ranges(self):
    scan = MockLaserScan([], -np.pi/4, np.pi/4)
    lidar_callback(scan)
    cv2.imshow.assert_called_once()
    cv2.waitKey.assert_called_once()

```
#### Ruis tussen de data
```

def test_nan_values(self):
    ranges = [1.0, float('nan'), 2.0, float('nan')] * 25
    scan = MockLaserScan(ranges, -np.pi/4, np.pi/4)
    lidar_callback(scan)
    cv2.imshow.assert_called_once()
    cv2.waitKey.assert_called_once()

```
#### Oneinig nummer in data
```

def test_infinite_values(self):
    ranges = [1.0, float('inf'), 2.0, float('-inf')] * 25
    scan = MockLaserScan(ranges, -np.pi/4, np.pi/4)
    lidar_callback(scan)
    cv2.imshow.assert_called_once()
    cv2.waitKey.assert_called_once()

```

### Resultaat

![Test-data](/Gazebo/lidar/media/Test-data.png)