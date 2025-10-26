class Solution {
public:
    vector<int> spiralOrder(vector<vector<int>>& grid) {
        vector<int> collected;
        int topRow = 0, bottomRow = grid.size() - 1;
        int leftCol = 0, rightCol = grid[0].size() - 1;

        while (topRow <= bottomRow && leftCol <= rightCol) {
            for (int c = leftCol; c <= rightCol; ++c)
                collected.push_back(grid[topRow][c]);
            ++topRow;

            for (int r = topRow; r <= bottomRow; ++r)
                collected.push_back(grid[r][rightCol]);
            --rightCol;

            if (topRow <= bottomRow) {
                for (int c = rightCol; c >= leftCol; --c)
                    collected.push_back(grid[bottomRow][c]);
            --bottomRow;
            }

            if (leftCol <= rightCol) {
                for (int r = bottomRow; r >= topRow; --r)
                    collected.push_back(grid[r][leftCol]);
                ++leftCol;
            }
        }

        return collected;
    }
};
