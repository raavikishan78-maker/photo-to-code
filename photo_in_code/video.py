import cv2
import os

def ascii_video(photo, output, color=True):
    CHARS = ".:-=+*#%@"
    video = cv2.VideoCapture(photo)
    fps = video.get(cv2.CAP_PROP_FPS)
    frames = video.get(cv2.CAP_PROP_FRAME_COUNT)

    if fps <= 0 or frames <= 0:
        video.release()
        return "Invalid video"

    if frames / fps > 30:
        video.release()
        return "Maximum 30 second allowed"
    w = 240
    h = 77

    writer = cv2.VideoWriter(
        output,
        cv2.VideoWriter_fourcc(*"mp4v"), 
        fps, 
        (w*8,h*14)
    )

    if not writer.isOpened():
        video.release()
        return "Cannot create output video"

    while True:
        ret,frame = video.read()

        if not ret:
            break

        small = cv2.resize(frame,(w,h))
        gray = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY)

        canvas = cv2.resize(small,(w*8,h*14))
        canvas[:] = 0

        for y in range(h):
            for x in range(w):
                b = int(gray[y,x])
                c = CHARS[b*(len(CHARS)-1)//255]

                if color:
                    rgb = tuple(map(int, small[y, x]))
                else:
                    rgb = (255, 255, 255)

                cv2.putText(
                    canvas, c,
                    (x*8,y*14+12),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.35, rgb, 1
                )
        writer.write(canvas)
    video.release()
    writer.release()
    return output

if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)

    print(ascii_video(
          "test.mp4",
         "outputs/ascii_video.mp4"
     ))