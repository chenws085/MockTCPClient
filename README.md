# send2unity.py
TCP-Client, sample code to send msg to unity. (which target is getting shot and the relative position)
### data format
##### Number ("No"):
0-index, range: 0-5, inclusive
##### relative position (x, y): 
- center: (0, 0)
- up-left: (0.25, 0.25)
- down-right: (-0.25, -0.25)
### example
```python
if __name__ == "__main__":
    test_data = {
        "No": 1,
        "x": 0.25,
        "y": -0.25
    }
    send_json_message(test_data)
```
# mock_receiver.py
TCP-server, will reveive and parse json msg, but the actual server will run on unity in C#.
