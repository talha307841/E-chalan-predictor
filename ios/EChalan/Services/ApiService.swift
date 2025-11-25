import Foundation

class ApiService {
    private let baseURL = "http://127.0.0.1:8000/api/v1"
    
    func fetchCameras(bbox: String, completion: @escaping (Result<CameraResponse, Error>) -> Void) {
        guard let url = URL(string: "\(baseURL)/cameras?bbox=\(bbox)") else {
            completion(.failure(NSError(domain: "Invalid URL", code: -1)))
            return
        }
        
        URLSession.shared.dataTask(with: url) { data, response, error in
            if let error = error {
                completion(.failure(error))
                return
            }
            
            guard let data = data else {
                completion(.failure(NSError(domain: "No data", code: -1)))
                return
            }
            
            do {
                let decoder = JSONDecoder()
                let response = try decoder.decode(CameraResponse.self, from: data)
                completion(.success(response))
            } catch {
                completion(.failure(error))
            }
        }.resume()
    }
}

