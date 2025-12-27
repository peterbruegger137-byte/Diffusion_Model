package com.example.diffusion.model;

import jakarta.persistence.*;
import java.time.LocalDateTime;

@Entity
@Table(name = "generated_images")
public class GeneratedImage {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    private String prompt;

    @Lob
    @Column(columnDefinition = "LONGTEXT")
    private String base64Data; // Das eigentliche Bild

    private Integer gpuId;

    private LocalDateTime createdAt;

    // Standard-Konstruktor (wichtig für JPA)
    public GeneratedImage() {
        this.createdAt = LocalDateTime.now();
    }

    // Getter und Setter (Damit Java auf die Daten zugreifen kann)
    public Long getId() { return id; }
    public void setId(Long id) { this.id = id; }

    public String getPrompt() { return prompt; }
    public void setPrompt(String prompt) { this.prompt = prompt; }

    public String getBase64Data() { return base64Data; }
    public void setBase64Data(String base64Data) { this.base64Data = base64Data; }

    public Integer getGpuId() { return gpuId; }
    public void setGpuId(Integer gpuId) { this.gpuId = gpuId; }

    public LocalDateTime getCreatedAt() { return createdAt; }
    public void setCreatedAt(LocalDateTime createdAt) { this.createdAt = createdAt; }
}