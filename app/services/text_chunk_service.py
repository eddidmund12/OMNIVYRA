class TextChunkService:

    @staticmethod
    def split(text, chunk_size=1000, overlap=200):
        if not text:
            return[]
        chunks= []
        start= 0
        while start < len(text):
            end=start + chunk_size
            chunk= text[start: end].strip()

            if chunk:
                chunks.append(chunk)

            start += chunk_size - overlap

        return chunks