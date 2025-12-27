package com.example.diffusion.controller;

import com.example.diffusion.model.GeneratedImage;
import com.example.diffusion.service.DiffusionManagerService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/api/diffusion")
public class DiffusionController {

    @Autowired
    private DiffusionManagerService diffusionService;

    @PostMapping("/generate")
    public List<GeneratedImage> startGeneration(@RequestBody Map<String, String> request) {
        String prompt = request.get("prompt");
        // Ruft deinen Service auf, der die 4 GPUs ansteuert
        return diffusionService.generateOnAllGpus(prompt);
    }
}