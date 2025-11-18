package com.tarea4.tarea4.controllers;

import org.springframework.web.bind.annotation.RestController;

import com.tarea4.tarea4.models.AvisoAdop;
import com.tarea4.tarea4.services.ApiService;

import java.util.List;
import java.util.Map;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;


@RestController
public class ApiController {
    private final com.tarea4.tarea4.services.ApiService apiService;

    public ApiController(ApiService apiService) {
        this.apiService = apiService;
    }

    @GetMapping("/avisosAdop")
    public List<AvisoAdop> getTotalAvisos(){
        return apiService.getTotalAvisos();
    }

    @PostMapping("/avisosAdop/{id}/notas")    
    public Map<String, Double> addNota(@PathVariable Long id, @RequestBody Map<String, Double> request){
        Double nota = request.get("nota");
        Double prom = apiService.addNotaProm(id, nota);
        return Map.of("promedio", prom);
    }

    @GetMapping("/avisosAdop/{id}/promedio")
    public Map<String, Double> getPromedio(@PathVariable Long id){
        Double promedio = apiService.getPromedio(id);
        return Map.of("promedio", promedio);
    }
}
