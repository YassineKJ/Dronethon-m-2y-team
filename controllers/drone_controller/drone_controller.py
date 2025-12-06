"""
Drone Controller - Object Detection System
Detects: Fire Extinguisher, Medicine Bottle, Telephone, Human (Pedestrian)
"""

from controller import Robot


# Target objects to detect
TARGET_OBJECTS = [
    "fire extinguisher",
    "medicine bottle",
    "telephone",
    "pedestrian"
]


def setup_camera(robot, timestep):
    """Initialize and configure the camera with recognition."""
    camera = robot.getDevice("camera")

    if camera is None:
        print("ERROR: Camera not found")
        return None

    camera.enable(timestep)

    # Check if recognition is available
    if not camera.hasRecognition():
        print("ERROR: Camera does not have Recognition enabled")
        print("Make sure the world file has Recognition node in the camera")
        return None

    camera.recognitionEnable(timestep)

    print("Camera initialized successfully")
    print(f"Resolution: {camera.getWidth()}x{camera.getHeight()}")
    print(f"Looking for: {', '.join(TARGET_OBJECTS)}")
    print("-" * 50)

    return camera


def is_target_object(name):
    """Check if the object name matches one of our targets."""
    if name is None:
        return False

    name_lower = name.lower()
    for target in TARGET_OBJECTS:
        if target in name_lower:
            return True
    return False


def calculate_distance(position):
    """Calculate distance from camera to object."""
    x, y, z = position
    return (x**2 + y**2 + z**2) ** 0.5


def process_detected_objects(camera, detected_set):
    """Process and log newly detected objects."""
    objects = camera.getRecognitionObjects()

    for obj in objects:
        obj_id = obj.getId()
        name = obj.getModel()
        position = obj.getPosition()

        # Skip if not a target object
        if not is_target_object(name):
            continue

        # Skip if already detected (avoid spam)
        detection_key = f"{name}_{obj_id}"
        if detection_key in detected_set:
            continue

        # Mark as detected
        detected_set.add(detection_key)

        # Calculate distance
        distance = calculate_distance(position)

        # Log detection
        print(f"\n[DETECTED] {name}")
        print(f"  Position (x, y, z): ({position[0]:.2f}, {position[1]:.2f}, {position[2]:.2f})")
        print(f"  Distance: {distance:.2f} meters")
        print("-" * 50)


def main():
    """Main controller function."""
    # Initialize robot
    robot = Robot()
    timestep = int(robot.getBasicTimeStep())

    print("=" * 50)
    print("DRONE OBJECT DETECTION SYSTEM")
    print("=" * 50)

    # Setup camera
    camera = setup_camera(robot, timestep)
    if camera is None:
        return

    # Track detected objects to avoid duplicate logs
    detected_objects = set()

    # Main loop
    while robot.step(timestep) != -1:
        process_detected_objects(camera, detected_objects)


if __name__ == "__main__":
    main()
