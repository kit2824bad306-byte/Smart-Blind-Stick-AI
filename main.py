import cv2
import time

from detection import detect_objects
from voice import speak


def main():

    camera = cv2.VideoCapture(0)

    if not camera.isOpened():

        print("Camera not detected!")

        return

    print("Smart Blind Stick Started!")

    speak("Smart blind stick system started")

    last_spoken = ""
    last_time = 0

    while True:

        ret, frame = camera.read()

        if not ret:
            print("Unable to read camera")
            break

        objects = detect_objects(frame)

        current_time = time.time()

        for obj in objects:

            name = obj["name"]

            confidence = obj["confidence"]

            x1, y1, x2, y2 = obj["box"]

            # Draw detection box
            cv2.rectangle(
                frame,
                (x1, y1),
                (x2, y2),
                (0, 255, 0),
                2
            )

            label = f"{name}: {confidence:.2f}"

            cv2.putText(
                frame,
                label,
                (x1, y1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 255, 0),
                2
            )

        # Voice alert
        if objects:

            closest_object = max(
                objects,
                key=lambda obj:
                (obj["box"][2] - obj["box"][0]) *
                (obj["box"][3] - obj["box"][1])
            )

            object_name = closest_object["name"]

            if (
                object_name != last_spoken
                or current_time - last_time > 4
            ):

                speak(f"{object_name} detected")

                last_spoken = object_name

                last_time = current_time

        cv2.imshow(
            "Smart Blind Stick - Object Detection",
            frame
        )

        # Press Q to stop
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    camera.release()

    cv2.destroyAllWindows()


if __name__ == "__main__":

    main()