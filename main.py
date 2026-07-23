import os
import cv2
import time
import shutil
import numpy as np
from ultralytics import YOLO

# ==========================================================
# KONFIGURASI
# ==========================================================

MODEL_PATH = "yolov8n.pt"

INPUT_FOLDER = "input_images"

OUTPUT_FOLDER = "output"

OUTPUT_IMAGE = os.path.join(OUTPUT_FOLDER, "images")

OUTPUT_VIDEO = os.path.join(OUTPUT_FOLDER, "videos")

SCREENSHOT_FOLDER = os.path.join(OUTPUT_FOLDER, "screenshots")

CONFIDENCE = 0.5

IMAGE_EXT = (".jpg", ".jpeg", ".png")

VIDEO_EXT = (".mp4", ".avi", ".mov", ".mkv")

# ==========================================================
# LOAD MODEL
# ==========================================================

print("=" * 60)
print("YOLOv8 Object Detection")
print("=" * 60)

if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(
        f"Model {MODEL_PATH} tidak ditemukan."
    )

model = YOLO(MODEL_PATH)

# ==========================================================
# MEMBUAT FOLDER OUTPUT
# ==========================================================

if os.path.exists(OUTPUT_FOLDER):
    shutil.rmtree(OUTPUT_FOLDER)

os.makedirs(OUTPUT_IMAGE)

os.makedirs(OUTPUT_VIDEO)

os.makedirs(SCREENSHOT_FOLDER)

# ==========================================================
# KELAS YANG AKAN DIHITUNG
# ==========================================================

TARGET_CLASSES = {

    0: "Person",

    2: "Car",

    3: "Motorcycle",

    5: "Bus",

    7: "Phone"

}

# ==========================================================
# WARNA BOUNDING BOX
# ==========================================================

COLORS = {

    0: (0,255,0),

    2: (255,0,0),

    3: (0,255,255),

    5: (255,255,0),

    7: (0,0,255)

}

# ==========================================================
# GAMBAR BOUNDING BOX
# ==========================================================

def draw_boxes(frame, result):

    counter = {

        "Person":0,

        "Car":0,

        "Motorcycle":0,

        "Bus":0,

        "Phone":0

    }

    boxes = result.boxes

    if boxes is None:
        return frame,counter

    for box in boxes:

        cls = int(box.cls[0])

        conf = float(box.conf[0])

        if cls not in TARGET_CLASSES:
            continue

        x1,y1,x2,y2 = map(int,box.xyxy[0])

        label = TARGET_CLASSES[cls]

        counter[label]+=1

        color = COLORS[cls]

        cv2.rectangle(
            frame,
            (x1,y1),
            (x2,y2),
            color,
            2
        )

        cv2.putText(
            frame,
            f"{label} {conf:.2f}",
            (x1,y1-10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            color,
            2
        )

    return frame,counter

# ==========================================================
# TAMPILKAN INFO
# ==========================================================

def draw_information(frame,counter,fps):

    y = 30

    cv2.putText(
        frame,
        f"FPS : {fps:.2f}",
        (10,y),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0,255,255),
        2
    )

    y+=35

    for key,value in counter.items():

        cv2.putText(
            frame,
            f"{key} : {value}",
            (10,y),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255,255,255),
            2
        )

        y+=30

    total = (
        counter["Car"]+
        counter["Motorcycle"]+
        counter["Bus"]+
        counter["Phone"]
    )

    cv2.putText(
        frame,
        f"Total Kendaraan : {total}",
        (10,y+20),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0,255,0),
        2
    )

    return frame

# ==========================================================
# DETEKSI GAMBAR
# ==========================================================

def process_image(image_path):

    print(f"\nMemproses gambar : {os.path.basename(image_path)}")

    results = model.predict(
        source=image_path,
        conf=CONFIDENCE,
        verbose=False
    )

    frame = cv2.imread(image_path)

    frame, counter = draw_boxes(frame, results[0])

    frame = draw_information(frame, counter, 0)

    output_path = os.path.join(
        OUTPUT_IMAGE,
        os.path.basename(image_path)
    )

    cv2.imwrite(output_path, frame)

    print("Selesai disimpan :", output_path)


# ==========================================================
# DETEKSI VIDEO
# ==========================================================

def process_video(video_path):

    print(f"\nMemproses video : {os.path.basename(video_path)}")

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        print("Video tidak dapat dibuka.")
        return

    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    fps_video = cap.get(cv2.CAP_PROP_FPS)

    if fps_video <= 0:
        fps_video = 30

    total_frame = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

    output_path = os.path.join(
        OUTPUT_VIDEO,
        os.path.basename(video_path)
    )

    fourcc = cv2.VideoWriter_fourcc(*"mp4v")

    writer = cv2.VideoWriter(
        output_path,
        fourcc,
        fps_video,
        (width, height)
    )

    if not writer.isOpened():

        print("VideoWriter gagal.")

        print("Silakan install ffmpeg atau gunakan OpenCV terbaru.")

        return

    frame_number = 0

    start_time = time.time()

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        results = model.predict(
            source=frame,
            conf=CONFIDENCE,
            verbose=False
        )

        frame, counter = draw_boxes(frame, results[0])

        current_time = time.time()

        fps = 1 / (current_time - start_time)

        start_time = current_time

        frame = draw_information(frame, counter, fps)

        writer.write(frame)

        frame_number += 1

        if frame_number % 30 == 0:

            progress = (frame_number / total_frame) * 100

            print(
                f"Frame {frame_number}/{total_frame} "
                f"({progress:.1f}%)"
            )

    cap.release()

    writer.release()

    print("Video selesai.")

    print("Disimpan :", output_path)

    # ==========================================================
# WEBCAM REALTIME
# ==========================================================

def webcam_detection():

    print("\nMenjalankan Webcam...")

    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Webcam tidak ditemukan.")
        return

    start = time.time()

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        results = model.predict(
            source=frame,
            conf=CONFIDENCE,
            verbose=False
        )

        frame, counter = draw_boxes(frame, results[0])

        now = time.time()

        fps = 1 / (now - start)

        start = now

        frame = draw_information(frame, counter, fps)

        cv2.imshow("YOLOv8 Webcam", frame)

        key = cv2.waitKey(1) & 0xFF

        # Tombol Q keluar
        if key == ord("q"):
            break

        # Tombol S screenshot
        elif key == ord("s"):

            filename = time.strftime("%Y%m%d_%H%M%S") + ".jpg"

            save_path = os.path.join(
                SCREENSHOT_FOLDER,
                filename
            )

            cv2.imwrite(save_path, frame)

            print("Screenshot disimpan :", save_path)

    cap.release()

    cv2.destroyAllWindows()


# ==========================================================
# PROSES SEMUA FILE
# ==========================================================

def process_all_files():

    if not os.path.exists(INPUT_FOLDER):

        print("Folder input tidak ditemukan.")

        return

    files = os.listdir(INPUT_FOLDER)

    if len(files) == 0:

        print("Folder input kosong.")

        return

    for file in files:

        path = os.path.join(INPUT_FOLDER, file)

        ext = os.path.splitext(file)[1].lower()

        if ext in IMAGE_EXT:

            process_image(path)

        elif ext in VIDEO_EXT:

            process_video(path)

        else:

            print(f"Lewati : {file}")


# ==========================================================
# MENU
# ==========================================================

def menu():

    while True:

        print("\n==============================")
        print("      MENU YOLOv8")
        print("==============================")
        print("1. Deteksi Foto")
        print("2. Deteksi Video + Tracking")
        print("3. Webcam")
        print("4. Keluar")
        print("==============================")

        pilih = input("Pilih menu : ")

        if pilih == "1":

            process_all_files()

        elif pilih == "2":

            nama = input("Masukkan nama video (contoh: video.mp4): ")

            path = os.path.join(INPUT_FOLDER, nama)

            if os.path.exists(path):
                process_video_tracking(path)
             
            else:
                print("Video tidak ditemukan.")

        elif pilih == "3":
            webcam_detection()
    
        elif pilih == "4":
            print("Keluar dari program.")
            break





# ==========================================================
# MAIN
# ==========================================================

if __name__ == "__main__":

    menu()

    # ==========================================================
# TRACKING DENGAN BYTETRACK
# ==========================================================

TRACKED_CLASSES = [0, 2, 3, 5, 7]

tracked_ids = set()

vehicle_total = 0


def process_video_tracking(video_path):

    global vehicle_total

    print(f"\nTracking Video : {os.path.basename(video_path)}")

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        print("Video gagal dibuka.")
        return

    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps_video = cap.get(cv2.CAP_PROP_FPS)

    if fps_video <= 0:
        fps_video = 30

    output_path = os.path.join(
        OUTPUT_VIDEO,
        "tracking_" + os.path.basename(video_path)
    )

    writer = cv2.VideoWriter(
        output_path,
        cv2.VideoWriter_fourcc(*"mp4v"),
        fps_video,
        (width, height)
    )

    start = time.time()

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        results = model.track(
            source=frame,
            persist=True,
            tracker="bytetrack.yaml",
            classes=TRACKED_CLASSES,
            conf=CONFIDENCE,
            verbose=False
        )

        annotated = frame.copy()

        counter = {
            "Person":0,
            "Car":0,
            "Motorcycle":0,
            "Bus":0,
            "Truck":0
        }

        if len(results):

            r = results[0]

            if r.boxes is not None:

                boxes = r.boxes

                for box in boxes:

                    cls = int(box.cls[0])

                    conf = float(box.conf[0])

                    x1,y1,x2,y2 = map(int,box.xyxy[0])

                    if box.id is None:
                        continue

                    track_id = int(box.id[0])

                    if cls == 0:
                        label = "Person"
                    elif cls == 2:
                        label = "Car"
                    elif cls == 3:
                        label = "Motorcycle"
                    elif cls == 5:
                        label = "Bus"
                    elif cls == 7:
                        label = "Truck"
                    else:
                        continue

                    counter[label] += 1

                    if cls != 0:

                        if track_id not in tracked_ids:

                            tracked_ids.add(track_id)

                            vehicle_total += 1

                    color = COLORS.get(cls,(255,255,255))

                    cv2.rectangle(
                        annotated,
                        (x1,y1),
                        (x2,y2),
                        color,
                        2
                    )

                    cv2.putText(
                        annotated,
                        f"{label} ID:{track_id}",
                        (x1,y1-10),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.6,
                        color,
                        2
                    )

        fps = 1/(time.time()-start)

        start=time.time()

        annotated = draw_information(
            annotated,
            counter,
            fps
        )

        cv2.putText(
            annotated,
            f"Total Kendaraan : {vehicle_total}",
            (10,350),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.9,
            (0,255,0),
            2
        )

        writer.write(annotated)

        cv2.imshow("Tracking",annotated)

        key=cv2.waitKey(1)&0xFF

        if key==ord("q"):
            break

    cap.release()

    writer.release()

    cv2.destroyAllWindows()

    print("Tracking selesai.")

    print("Video disimpan :",output_path)

    print("Jumlah kendaraan :",vehicle_total)