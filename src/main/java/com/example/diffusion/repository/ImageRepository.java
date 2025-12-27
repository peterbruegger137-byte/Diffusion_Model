package com.example.diffusion.repository;

import com.example.diffusion.model.GeneratedImage;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

/**
 * Dieses Interface verwaltet die Speicherung deiner Bilder in der Datenbank.
 * Durch 'JpaRepository' erhältst du automatisch Methoden wie .save(), .findAll(), etc.
 */
@Repository
public interface ImageRepository extends JpaRepository<GeneratedImage, Long> {
    // Hier kannst du später eigene Such-Methoden hinzufügen,
    // zum Beispiel: List<GeneratedImage> findByPromptContaining(String keyword);
}