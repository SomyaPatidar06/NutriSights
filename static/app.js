const { createApp, ref, reactive, computed } = Vue;

const app = createApp({
    setup() {
        const inputIngredients = ref("");
        const loading = ref(false);
        const result = ref(null);
        const showProfile = ref(false);

        // Twin Profile State
        const profile = reactive({
            name: "Somya",
            sensitivities: ["sugar_sensitive"] // Default
        });

        const sensitivityOptions = [
            { id: "sugar_sensitive", label: "Sugar Crash" },
            { id: "bloating", label: "Prone to Bloating" },
            { id: "dairy_free", label: "Lactose Intolerant" },
            { id: "keto", label: "Keto / Low Carb" }
        ];

        // Computed Styles for Twin Indicator
        const twinColor = computed(() => {
            if (result.value?.twin_reaction === 'happy') return 'bg-green-500 shadow-[0_0_10px_rgba(34,197,94,0.8)]';
            if (result.value?.twin_reaction === 'sluggish') return 'bg-red-500 shadow-[0_0_10px_rgba(239,68,68,0.8)]';
            if (result.value?.twin_reaction === 'bloated') return 'bg-orange-500 shadow-[0_0_10px_rgba(249,115,22,0.8)]';
            return 'bg-blue-400 shadow-[0_0_10px_rgba(96,165,250,0.8)]';
        });

        const verdictClasses = computed(() => {
            if (!result.value) return '';
            const color = result.value.verdict_color;
            if (color === 'green') return 'bg-green-500/10 border-green-500/20 text-green-200';
            if (color === 'red') return 'bg-red-500/10 border-red-500/20 text-red-200';
            if (color === 'orange') return 'bg-orange-500/10 border-orange-500/20 text-orange-200';
            return 'bg-white/5 border-white/10 text-gray-200';
        });

        // Actions
        const toggleProfileModal = () => {
            showProfile.value = !showProfile.value;
        };

        const toggleSensitivity = (id) => {
            if (profile.sensitivities.includes(id)) {
                profile.sensitivities = profile.sensitivities.filter(s => s !== id);
            } else {
                profile.sensitivities.push(id);
            }
        };

        const fillPreset = (type) => {
            if (type === 'soda') {
                inputIngredients.value = "Carbonated Water, High Fructose Corn Syrup, Caramel Color, Phosphoric Acid, Natural Flavors, Caffeine.";
            } else if (type === 'snack') {
                inputIngredients.value = "Enriched Flour, Sugar, Palm Oil, Salt, Baking Soda, Soy Lecithin, Artificial Flavor.";
            }
        };

        const analyze = async () => {
            loading.value = true;
            result.value = null; // Reset

            try {
                const response = await fetch('/analyze', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({
                        ingredients: inputIngredients.value,
                        user_profile: profile
                    })
                });

                if (!response.ok) throw new Error("Analysis failed");

                const data = await response.json();
                result.value = data;
            } catch (e) {
                console.error(e);
                alert("Failed to analyze. Is the backend running?");
            } finally {
                loading.value = false;
            }
        };

        return {
            inputIngredients,
            loading,
            result,
            profile,
            showProfile,
            sensitivityOptions,
            twinColor,
            verdictClasses,
            toggleProfileModal,
            toggleSensitivity,
            fillPreset,
            analyze
        };
    }
});

app.mount('#app');
