# Kaplumbağayla Yıldız Çizme (`yildiz_py`)

ROS 2 Humble ve `turtlesim` kullanılarak 5 köşeli yıldız çizen Python paketi.

## Özellikler
- Temel `ilerle` ve `don` fonksiyonları ile başlangıç konumuna ve açısına yerleşir.
- Çizime başlamadan önce `/clear` servisini çağırarak ekranı temizler.
- `kenar` parametresi (varsayılan `4.0`) uzunluğunda 5 kez ileri gidip `144°` dönerek ekranın ortasında 5 köşeli yıldız çizer.

## Kurulum ve Çalıştırma

```bash
cd ~/ros2_ws
colcon build --packages-select yildiz_py
source install/setup.bash
```

1. Terminal (Simülasyon):
```bash
ros2 run turtlesim turtlesim_node
```

2. Terminal (Varsayılan `kenar=4.0`):
```bash
source ~/ros2_ws/install/setup.bash
ros2 run yildiz_py yildiz
```

Farklı kenar uzunluğu ile çalıştırma:
```bash
ros2 run yildiz_py yildiz --ros-args -p kenar:=3.0
```
