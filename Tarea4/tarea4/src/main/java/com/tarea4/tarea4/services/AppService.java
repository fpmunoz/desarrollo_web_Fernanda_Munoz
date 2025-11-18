package com.tarea4.tarea4.services;

import java.util.HashMap;
import java.util.List;
import java.util.Map;

import org.springframework.stereotype.Service;

import com.tarea4.tarea4.models.AvisoAdop;
import com.tarea4.tarea4.models.AvisoAdopRepository;
import com.tarea4.tarea4.models.Nota;
import com.tarea4.tarea4.models.NotaRepository;

@Service
public class AppService {
    private final AvisoAdopRepository avisoAdopRepository;
    private final NotaRepository notaRepository;
    
    public AppService(AvisoAdopRepository avisoAdopRepository, NotaRepository notaRepository){
        this.avisoAdopRepository = avisoAdopRepository;
        this.notaRepository = notaRepository;
    }

    public List<AvisoAdop> getTotalAvisos(){
        return avisoAdopRepository.findAll();
    }

    public List<Nota> getNotasByAvisoId(Long id){
        return notaRepository.findByAvisoId(id);
    }

    public Double getPromedio(Long id){
        List<Nota> notas = getNotasByAvisoId(id);
        if (notas.isEmpty()){
            return 0.0;
        }
        Integer total = notas.size();
        Double sum = 0.0;
        for (Nota nota: notas){
            sum += nota.getNota();
        }
        Double prom = (double) sum/total;
        return prom;
    }

    public Map<Long, Double> getTotalPromedios(){
        List<AvisoAdop> avisos = avisoAdopRepository.findAll();
        Map<Long, Double> promedios = new HashMap<>();
    
        for (AvisoAdop aviso : avisos) {
            Double promedio = getPromedio(aviso.getId());
            promedios.put(aviso.getId(), promedio);
        }
        return promedios;
    }
}
