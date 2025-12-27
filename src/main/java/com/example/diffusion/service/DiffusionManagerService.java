package com.example.diffusion.service;

import com.example.diffusion.model.GeneratedImage;
import com.example.diffusion.repository.ImageRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import org.springframework.web.client.RestTemplate;
import java.util.*;
import java.util.stream.Collectors;

@Service
public class DiffusionManagerService {

    @Autowired
    private ImageRepository repository;

    private final List<String> workerUrls = List.of(
        "http://localhost:8000/generate",
        "http://localhost:8001/generate",
        "http://localhost:8002/generate",
        "http://localhost:8003/generate"
    );

    public List<GeneratedImage> generateOnAllGpus(String prompt) {
        RestTemplate restTemplate = new RestTemplate();

        // parallelStream sorgt dafür, dass alle 4 Requests gleichzeitig rausgehen!
        return workerUrls.parallelStream().map(url -> {
            try {
                String finalUrl = url + "?prompt=" + prompt;
                Map<String, Object> response = restTemplate.getForObject(finalUrl, Map.class);
                
                GeneratedImage img = new GeneratedImage();
                img.setPrompt(prompt);
                img.setBase64Data((String) response.get("image_base64"));
                img.setGpuId((Integer) response.get("gpu"));
                
                return repository.save(img); // Speichert in die Datenbank
            } catch (Exception e) {
                System.err.println("Fehler bei Worker " + url + ": " + e.getMessage());
                return null;
            }
        }).filter(Objects::nonNull).collect(Collectors.toList());
    }
}