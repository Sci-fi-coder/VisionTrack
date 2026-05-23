from scipy.spatial import distance as dist

from config import MAX_DISAPPEARED, MAX_DISTANCE, TRAJECTORY_LENGTH


class CentroidTracker:
    def __init__(self):
        self.nextObjectID = 0
        self.objects = {}
        self.disappeared = {}
        self.history = {}

    def register(self, centroid):
        object_id = self.nextObjectID
        self.objects[object_id] = centroid
        self.disappeared[object_id] = 0
        self.history[object_id] = [centroid]
        self.nextObjectID += 1

    def deregister(self, ID):
        del self.objects[ID]
        del self.disappeared[ID]
        del self.history[ID]

    def update(self, centroids):
        if len(centroids) == 0:
            for object_id in list(self.disappeared.keys()):
                self.disappeared[object_id] += 1

                if self.disappeared[object_id] > MAX_DISAPPEARED:
                    self.deregister(object_id)

            return self.objects

        if len(self.objects) == 0:
            for centroid in centroids:
                self.register(centroid)

            return self.objects

        object_ids = list(self.objects.keys())
        object_centroids = list(self.objects.values())

        distances = dist.cdist(object_centroids, centroids)
        rows = distances.min(axis=1).argsort()
        cols = distances.argmin(axis=1)[rows]

        used_rows = set()
        used_cols = set()

        for row, col in zip(rows, cols):
            if row in used_rows or col in used_cols:
                continue

            if distances[row, col] >= MAX_DISTANCE:
                continue

            object_id = object_ids[row]
            centroid = centroids[col]

            self.objects[object_id] = centroid
            self.disappeared[object_id] = 0
            self.history[object_id].append(centroid)
            self.history[object_id] = self.history[object_id][-TRAJECTORY_LENGTH:]

            used_rows.add(row)
            used_cols.add(col)

        unused_rows = set(range(distances.shape[0])).difference(used_rows)
        unused_cols = set(range(distances.shape[1])).difference(used_cols)

        for row in unused_rows:
            object_id = object_ids[row]
            self.disappeared[object_id] += 1

            if self.disappeared[object_id] > MAX_DISAPPEARED:
                self.deregister(object_id)

        for col in unused_cols:
            self.register(centroids[col])

        return self.objects
