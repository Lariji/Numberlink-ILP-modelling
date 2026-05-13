import java.io.*;
import java.util.*;

public class ConnectionFileParser {
    private RouteManager routeManager;
    private NetworkDeviceManager networkDeviceManager;

    public ConnectionFileParser(RouteManager routeManager, NetworkDeviceManager deviceManager) {
        this.routeManager = routeManager;
        this.networkDeviceManager = deviceManager;
    }
    public void parseConnections(String filePath) throws IOException {
        BufferedReader reader = new BufferedReader(new FileReader(filePath));
        String line;
        //reading the file and splitting devices
        while ((line = reader.readLine()) != null) {
            String[] devices = line.split("[, ]");
            String deviceId1 = devices[0].trim();
            String deviceId2 = devices[1].trim();
            //getting devices ids and adding to route manager
            NetworkDevice device1 = findDeviceById(deviceId1);
            NetworkDevice device2 = findDeviceById(deviceId2);
            if (device1 != null && device2 != null) {
                routeManager.addRoute(device1, device2, 1); // Assuming weight = 1 for simplicity
            }
        }
        reader.close();
    }
    // finding devices given id
    private NetworkDevice findDeviceById(String deviceId) {
        for (NetworkDevice device : networkDeviceManager.getDevices()) {
            if (device.getId().equals(deviceId)) {
                return device;
            }
        }
        return null;
    }
    
}
