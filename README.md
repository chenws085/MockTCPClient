# send2unity.py
TCP-Client, sample code to send which target is getting shot and the relative position
### data format
##### Number ("No"):
0-index, range: 0-5, inclusive
##### relative position (x, y): 
- center: (0, 0)
- up-left: (0.25, 0.25)
- down-right: (-0.25, -0.25)
### example
```python
    
    test_data = {
        "No": 1,
        "x": 0.25,
        "y": -0.25
    }
```
# mock_receiver.py
TCP-server, Actual server will run on unity in C#
