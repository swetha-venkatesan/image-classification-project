
# # from ultralytics import YOLO
# # import cv2
# # import os
# 
# model = YOLO(r'D:\Appro_Project_1(image_classification)\Appro_Project_1(image_classification)\best.pt')
# 
# #  to grt the data which is already given
# # image_path = r'D:\Appro_Project_1(image_classification)\Appro_Project_1(image_classification)\train\images\FreshPomegranate (70).jpg'
# 
# # results = model(image_path,save=True, conf=0.25)
# 
# # output_dir=results[0].save_dir
# # output_img_path = os.path.join(output_dir,os.path.basename(image_path))
# 
# # img=cv2.imread(output_img_path)
# # cv2.imshow('img',img)
# # cv2.waitKey(0)
# # cv2.destroyAllWindows()
# ---------------------------------------------------------------------------------------------------------------------------------------------

#  read the file from direct web cam

# from ultralytics import YOLO
# import cv2
# import os

# # Load the model
# model = YOLO(r'D:\Appro_Project_1(image_classification)\Appro_Project_1(image_classification)\best.pt')

# # Open webcam
# cap = cv2.VideoCapture(0)
# if not cap.isOpened():
#     print("Error: Could not open webcam")
#     exit()

# CONFIDENCE_THRESHOLD = 0.25

# while True:
#     ret, frame = cap.read()
#     if not ret:
#         break

#     # Predict using YOLO model
#     results = model.predict(source=frame, conf=CONFIDENCE_THRESHOLD, save=False, verbose=False)

#     # Annotate the frame
#     annotated_frame = results[0].plot()

#     # Show the frame
#     cv2.imshow('Real-Time Fruit Detection', annotated_frame)

#     # Quit with 'q' key
#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         break

# cap.release()
# cv2.destroyAllWindows()
# -----------------------------------------------------------------------------------------------------------------------------------------------------------------
from ultralytics import YOLO
import cv2
import os

# Load the model
model = YOLO(r'D:\Appro_Project_1(image_classification)\Appro_Project_1(image_classification)\best.pt')

cap=cv2.VideoCapture(0)
cap.set(3,640)
cap.set(4,480)

while True:
    success,frame=cap.read()
    if not success:
        print("failed to grab now")
        break

    results=model(frame,conf=0.25)

    annotated_frame=results[0].plot()

    cv2.imshow("real-time animal detection ",annotated_frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()