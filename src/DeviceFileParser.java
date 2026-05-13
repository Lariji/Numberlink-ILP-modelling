import java.io.*;
import java.util.*;

public class DeviceFileParser {
    private NetworkDeviceManager networkDeviceManager;

    public DeviceFileParser(NetworkDeviceManager manager) {
        this.networkDeviceManager = manager;
    }
    //reading the file line by line and splitting it into components
    public void parseDevices(String filePath) throws IOException {
        BufferedReader reader = new BufferedReader(new FileReader(filePath));
        String line;
        while ((line = reader.readLine()) != null) {
            String[] parts = line.split(", ");
            String deviceId = parts[0].trim();
            String deviceType = parts[1].trim();
            DeviceConfiguration config = null;
            // checking if configuration is present, and parsing it
            if (parts.length > 2) {
                String configString = parts[2].replace("Config:", "").trim();
                config = parseConfiguration(configString);
            }
            //adding devices to network manager
            NetworkDevice device = new NetworkDevice(deviceId, deviceType, config);
            networkDeviceManager.addDevice(device);
        }
        reader.close();
    }
    //parsing conviguration into hashmap
    private DeviceConfiguration parseConfiguration(String configString) {
        Map<String, String> configMap = new HashMap<>();
        String[] configs = configString.replace("{", "").replace("}", "").split(";");
        for (String config : configs) {
            String[] keyValue = config.split("=");
            configMap.put(keyValue[0].trim(), keyValue[1].trim());
        }
        return new DeviceConfiguration(configMap);
    }
}
