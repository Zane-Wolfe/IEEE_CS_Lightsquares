import cv2
import mediapipe as mp


# def main():
    # LED_Bounds = loadLEDBounds()
    # Initialize Mediapipe hands module
    # mp_hands = mp.solutions.hands
    # hands = mp_hands.Hands()

    # Open the webcam
    # cap = cv2.VideoCapture(0)

    # while True:
    #     ret, frame = cap.read()
    #
    #     if not ret:
    #         break

        # Convert BGR image to RGB
        # rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # Process the frame using Mediapipe hands module
        # results = hands.process(rgb_frame)

        # if results.multi_hand_landmarks:
        #     for hand_landmarks in results.multi_hand_landmarks:
        #         Get the x, y coordinates of the tip of the pointer finger (index 8)
        #         tip_x = int(hand_landmarks.landmark[mp_hands.HandLandmark.INDEX_FINGER_TIP].x * frame.shape[1])
        #         tip_y = int(hand_landmarks.landmark[mp_hands.HandLandmark.INDEX_FINGER_TIP].y * frame.shape[0])

                # Draw a circle at the tip of the pointer finger
                # cv2.circle(frame, (tip_x, tip_y), 1, (0, 0, 255), -1)

                # Print the x, y coordinates
                # print(f"Tip of pointer finger - X: {tip_x}, Y: {tip_y}")
                # led_index = checkIntercept(tip_x, tip_y, LED_Bounds)


        # Display the frame with annotations
        # cv2.imshow("Finger Tracking", frame)
        #
        # if cv2.waitKey(1) & 0xFF == ord('q'):
        #     break

    # Release resources
    # cap.release()
    # cv2.destroyAllWindows()


# main()
