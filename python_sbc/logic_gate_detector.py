#!/usr/bin/env python3
"""
Logic Gate Detector - Raspberry Pi / Arduino SBC Version
Detects logic gate diagrams via camera and displays results on HDMI
"""

import cv2
import serial
import numpy as np
import time
from threading import Thread
import sys

class LogicGateDetector:
    def __init__(self, camera_index=0, serial_port='/dev/ttyUSB0', baud_rate=9600):
        """Initialize camera, serial connection, and display"""
        
        # Camera setup
        self.camera = cv2.VideoCapture(camera_index)
        self.camera.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
        self.camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
        self.camera.set(cv2.CAP_PROP_FPS, 30)
        
        # Serial setup for Arduino communication
        try:
            self.serial = serial.Serial(serial_port, baud_rate, timeout=1)
            print(f"Serial connection established on {serial_port}")
        except Exception as e:
            print(f"Error connecting to serial port: {e}")
            self.serial = None
        
        # Gate data
        self.gates = ['WIRE', 'NOT', 'OR', 'AND', 'NOR', 'NAND', 'XOR', 'XNOR']
        self.current_gate = "UNKNOWN"
        self.gate_colors = {
            'WIRE': (255, 0, 0),    # Blue
            'NOT': (0, 255, 0),     # Green
            'OR': (0, 165, 255),    # Orange
            'AND': (255, 0, 0),     # Red
            'NOR': (255, 0, 255),   # Magenta
            'NAND': (0, 255, 255),  # Yellow
            'XOR': (0, 128, 255),   # Dark Orange
            'XNOR': (128, 0, 255)   # Purple
        }
        
        # Serial data
        self.latest_data = {
            'gate': 'UNKNOWN',
            'A': 0,
            'B': 0,
            'OUTPUT': 0
        }
        
        # Start serial reader thread
        if self.serial:
            self.serial_thread = Thread(target=self.read_serial_data, daemon=True)
            self.serial_thread.start()
    
    def read_serial_data(self):
        """Read data from Arduino via serial port"""
        buffer = ""
        while True:
            if self.serial.in_waiting:
                try:
                    data = self.serial.read().decode('utf-8', errors='ignore')
                    buffer += data
                    
                    if '\n' in buffer:
                        line = buffer.split('\n')[0]
                        buffer = buffer.split('\n', 1)[1]
                        
                        if line.startswith("GATE:"):
                            self.parse_serial_data(line)
                except Exception as e:
                    print(f"Serial read error: {e}")
                    buffer = ""
            time.sleep(0.01)
    
    def parse_serial_data(self, data):
        """Parse serial data from Arduino"""
        try:
            # Format: GATE:name,A:a,B:b,OUTPUT:output
            parts = data.split(',')
            for part in parts:
                if part.startswith('GATE:'):
                    self.latest_data['gate'] = part.split(':')[1]
                    self.current_gate = part.split(':')[1]
                elif part.startswith('A:'):
                    self.latest_data['A'] = int(part.split(':')[1])
                elif part.startswith('B:'):
                    self.latest_data['B'] = int(part.split(':')[1])
                elif part.startswith('OUTPUT:'):
                    self.latest_data['OUTPUT'] = int(part.split(':')[1])
        except Exception as e:
            print(f"Parse error: {e}")
    
    def detect_gate_symbol(self, frame):
        """Detect logic gate symbols in the frame using template matching"""
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Convert to HSV for better color detection
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        
        # Detect red areas (common in gate diagrams)
        lower_red = np.array([0, 100, 100])
        upper_red = np.array([10, 255, 255])
        mask = cv2.inRange(hsv, lower_red, upper_red)
        
        # Find contours
        contours, _ = cv2.findContours(mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
        
        if len(contours) > 0:
            num_contours = len(contours)
            if num_contours < 3:
                return "WIRE"
            elif num_contours < 5:
                return "NOT"
            elif num_contours < 7:
                return "OR"
            elif num_contours < 9:
                return "AND"
            else:
                return "UNKNOWN"
        
        return self.current_gate
    
    def draw_display(self, frame):
        """Draw display overlay with gate info and truth table"""
        height, width = frame.shape[:2]
        
        # Semi-transparent background for info panel
        overlay = frame.copy()
        cv2.rectangle(overlay, (10, 10), (500, 350), (0, 0, 0), -1)
        frame = cv2.addWeighted(overlay, 0.7, frame, 0.3, 0)
        
        # Get gate color
        gate_color = self.gate_colors.get(self.current_gate, (255, 255, 255))
        
        # Display current gate
        cv2.putText(frame, f"Gate: {self.current_gate}", (20, 50),
                   cv2.FONT_HERSHEY_SIMPLEX, 1.5, gate_color, 3)
        
        # Display inputs
        cv2.putText(frame, f"Input A: {self.latest_data['A']}", (20, 100),
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        cv2.putText(frame, f"Input B: {self.latest_data['B']}", (20, 140),
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        
        # Display output
        output_color = (0, 255, 0) if self.latest_data['OUTPUT'] else (0, 0, 255)
        cv2.putText(frame, f"Output: {self.latest_data['OUTPUT']}", (20, 180),
                   cv2.FONT_HERSHEY_SIMPLEX, 1, output_color, 2)
        
        # Display truth table for current gate
        cv2.putText(frame, "Truth Table:", (20, 230),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
        
        truth_tables = {
            'WIRE':  [(0, 0), (0, 1), (1, 0), (1, 1)],
            'NOT':   [(0, 1), (1, 0)],
            'OR':    [(0, 0), (0, 1), (1, 1), (1, 1)],
            'AND':   [(0, 0), (0, 0), (0, 1)],
            'NOR':   [(0, 1), (0, 0), (0, 0), (1, 0)],
            'NAND':  [(0, 1), (0, 1), (0, 1), (1, 0)],
            'XOR':   [(0, 0), (0, 1), (1, 1), (1, 0)],
            'XNOR':  [(0, 1), (0, 0), (0, 0), (1, 1)]
        }
        
        y_offset = 260
        table = truth_tables.get(self.current_gate, [])
        for i, (inp, out) in enumerate(table):
            cv2.putText(frame, f"{inp} -> {out}", (30, y_offset + i * 25),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (200, 200, 200), 1)
        
        # Display FPS and camera info
        cv2.putText(frame, "Logic Gate Tester", (width - 350, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
        cv2.putText(frame, "Camera: Active", (width - 350, 60),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 1)
        
        return frame
    
    def run(self):
        """Main loop - capture camera feed and display"""
        print("Starting Logic Gate Detector...")
        print("Press 'q' to quit")
        
        fps_counter = 0
        fps_time = time.time()
        
        try:
            while True:
                ret, frame = self.camera.read()
                if not ret:
                    print("Error reading camera frame")
                    break
                
                # Detect gate symbol
                self.detect_gate_symbol(frame)
                
                # Draw display overlay
                frame = self.draw_display(frame)
                
                # FPS counter
                fps_counter += 1
                if time.time() - fps_time > 1:
                    fps_text = f"FPS: {fps_counter}"
                    cv2.putText(frame, fps_text, (10, frame.shape[0] - 20),
                               cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
                    fps_counter = 0
                    fps_time = time.time()
                
                # Display on screen
                cv2.imshow("Logic Gate Tester - HDMI Output", frame)
                
                # Handle key press
                key = cv2.waitKey(1) & 0xFF
                if key == ord('q'):
                    print("Exiting...")
                    break
        
        except KeyboardInterrupt:
            print("\nInterrupted by user")
        
        finally:
            self.cleanup()
    
    def cleanup(self):
        """Clean up resources"""
        print("Cleaning up...")
        self.camera.release()
        if self.serial:
            self.serial.close()
        cv2.destroyAllWindows()

def main():
    """Main entry point"""
    # Customize these based on your setup
    camera_index = 0  # Change if using different camera
    serial_port = '/dev/ttyUSB0'  # Change for your Arduino board
    
    detector = LogicGateDetector(camera_index=camera_index, serial_port=serial_port)
    detector.run()

if __name__ == "__main__":
    main()