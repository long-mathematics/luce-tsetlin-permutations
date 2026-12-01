// Seeded finite-size diagnostic for the explicit three-plateau critical profile.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <random>
#include <stdexcept>
#include <string>
#include <vector>

using Sample = std::array<int, 4>;

void insert_clock(std::vector<double>& tops, double clock) {
    auto position = std::lower_bound(tops.begin(), tops.end(), clock);
    if (position == tops.end()) tops.push_back(clock);
    else *position = clock;
}

int main(int argc, char** argv) {
    if (argc != 5) {
        std::cerr << "usage: sample_quartic_crossings size pilot replications seed\n";
        return 1;
    }
    const int n = std::stoi(argv[1]), pilot = std::stoi(argv[2]), trials = std::stoi(argv[3]);
    if (n < 10 || pilot < 100 || trials < 1) return 1;
    const auto seed = std::stoull(argv[4]);
    std::mt19937_64 rng(seed);
    const double y = (-9 + 3*std::sqrt(21.0))/8;
    const double u = (8*y-3)/(10*y), v = u*std::cbrt(1-y);
    const double C = 3*(8*y-3)*std::pow(1-y, 5.0/6)/(10*std::pow(y, 1.5));
    const double A = C*u*u*std::sqrt(1-u)/std::pow(v, 2.5);
    const double total = A*A+1+C*C;
    const int cut = std::lround(n*A*A/total);
    const int end = std::lround(n*(A*A+1)/total);
    const double cut_time = -std::log(u), step = std::pow(n, -1.0/6);
    const std::array<double,3> pins = {cut_time, cut_time+step/2, cut_time+2*step};
    std::exponential_distribution<double> exponential(1);
    std::vector<double> left, right, all, clocks(n);
    auto sample = [&]() -> Sample {
        left.clear(); right.clear(); all.clear();
        for (int i = 0; i < n; ++i) {
            clocks[i] = exponential(rng)/(cut <= i && i < end ? 3 : 1);
            insert_clock(all, clocks[i]);
            if (i < cut) insert_clock(left, clocks[i]);
        }
        for (int i = n-1; i >= cut; --i) insert_clock(right, -clocks[i]);
        Sample result{};
        for (int j = 0; j < 3; ++j) {
            auto a = std::upper_bound(left.begin(), left.end(), pins[j]) - left.begin();
            auto b = std::lower_bound(right.begin(), right.end(), -pins[j]) - right.begin();
            result[j] = static_cast<int>(a+b);
        }
        result[3] = static_cast<int>(all.size());
        return result;
    };
    std::vector<int> calibration;
    for (int i = 0; i < pilot; ++i) calibration.push_back(sample()[0]);
    std::sort(calibration.begin(), calibration.end());
    const int threshold = calibration[(95*pilot-1)/100]+1;
    std::array<std::int64_t,8> masks{};
    std::int64_t full = 0;
    for (int i = 0; i < trials; ++i) {
        auto scores = sample();
        int mask = 0;
        for (int j = 0; j < 3; ++j) {
            if (scores[j] > scores[3]) throw std::logic_error("pin exceeds unrestricted LIS");
            if (scores[j] >= threshold) mask |= 1<<j;
        }
        ++masks[mask];
        full += scores[3] >= threshold;
    }
    std::cout << std::setprecision(10) << "n " << n << " pilot " << pilot << " trials " << trials
              << " seed " << seed << " cuts " << cut << ' ' << end << " threshold " << threshold
              << "\npins " << pins[0] << ' ' << pins[1] << ' ' << pins[2]
              << "\nfull " << full << "\nmask_counts";
    for (auto count : masks) std::cout << ' ' << count;
    std::cout << '\n';
}
